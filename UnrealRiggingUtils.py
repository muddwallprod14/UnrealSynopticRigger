#!/usr/bin/env python3
"""
Unreal Engine Rigging Utilities
Common rigging operations and helper functions
Inspired by Blur Studio's Synoptic rigging workflow
"""

import unreal
import math
import json
import os
from typing import Dict, List, Tuple, Optional, Any, Union
from dataclasses import dataclass
from enum import Enum
import numpy as np

class BoneType(Enum):
    """Types of bones in a rig"""
    ROOT = "root"
    PELVIS = "pelvis"
    SPINE = "spine"
    NECK = "neck"
    HEAD = "head"
    CLAVICLE = "clavicle"
    UPPERARM = "upperarm"
    LOWERARM = "lowerarm"
    HAND = "hand"
    THIGH = "thigh"
    CALF = "calf"
    FOOT = "foot"
    FINGER = "finger"
    TOE = "toe"
    TAIL = "tail"
    WING = "wing"
    CUSTOM = "custom"

class ControlShape(Enum):
    """Shapes for control objects"""
    CIRCLE = "circle"
    SQUARE = "square"
    DIAMOND = "diamond"
    ARROW = "arrow"
    CROSS = "cross"
    SPHERE = "sphere"
    CUBE = "cube"
    PYRAMID = "pyramid"
    CUSTOM = "custom"

@dataclass
class Vector3:
    """3D Vector class"""
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    
    def __add__(self, other):
        return Vector3(self.x + other.x, self.y + other.y, self.z + other.z)
    
    def __sub__(self, other):
        return Vector3(self.x - other.x, self.y - other.y, self.z - other.z)
    
    def __mul__(self, scalar):
        return Vector3(self.x * scalar, self.y * scalar, self.z * scalar)
    
    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)
    
    def normalize(self):
        mag = self.magnitude()
        if mag > 0:
            return Vector3(self.x / mag, self.y / mag, self.z / mag)
        return Vector3(0, 0, 0)
    
    def to_unreal_vector(self):
        return unreal.Vector(self.x, self.y, self.z)
    
    def to_tuple(self):
        return (self.x, self.y, self.z)

@dataclass
class Quaternion:
    """Quaternion class for rotations"""
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    w: float = 1.0
    
    def to_unreal_quat(self):
        return unreal.Quat(self.x, self.y, self.z, self.w)
    
    def to_euler(self):
        """Convert quaternion to Euler angles (degrees)"""
        # Roll (x-axis rotation)
        sinr_cosp = 2 * (self.w * self.x + self.y * self.z)
        cosr_cosp = 1 - 2 * (self.x * self.x + self.y * self.y)
        roll = math.atan2(sinr_cosp, cosr_cosp)
        
        # Pitch (y-axis rotation)
        sinp = 2 * (self.w * self.y - self.z * self.x)
        if abs(sinp) >= 1:
            pitch = math.copysign(math.pi / 2, sinp)
        else:
            pitch = math.asin(sinp)
        
        # Yaw (z-axis rotation)
        siny_cosp = 2 * (self.w * self.z + self.x * self.y)
        cosy_cosp = 1 - 2 * (self.y * self.y + self.z * self.z)
        yaw = math.atan2(siny_cosp, cosy_cosp)
        
        return Vector3(math.degrees(roll), math.degrees(pitch), math.degrees(yaw))
    
    @classmethod
    def from_euler(cls, roll: float, pitch: float, yaw: float):
        """Create quaternion from Euler angles (degrees)"""
        roll = math.radians(roll)
        pitch = math.radians(pitch)
        yaw = math.radians(yaw)
        
        cr = math.cos(roll * 0.5)
        sr = math.sin(roll * 0.5)
        cp = math.cos(pitch * 0.5)
        sp = math.sin(pitch * 0.5)
        cy = math.cos(yaw * 0.5)
        sy = math.sin(yaw * 0.5)
        
        return cls(
            x=cr * sp * cy + sr * cp * sy,
            y=cr * sp * sy - sr * cp * cy,
            z=sr * sp * cy + cr * cp * sy,
            w=cr * cp * cy - sr * sp * sy
        )

@dataclass
class Transform:
    """Transform class combining position, rotation, and scale"""
    position: Vector3 = Vector3()
    rotation: Quaternion = Quaternion()
    scale: Vector3 = Vector3(1, 1, 1)
    
    def to_unreal_transform(self):
        return unreal.Transform(
            translation=self.position.to_unreal_vector(),
            rotation=self.rotation.to_unreal_quat(),
            scale3d=self.scale.to_unreal_vector()
        )

class UnrealRiggingUtils:
    """
    Utility class for common rigging operations in Unreal Engine
    """
    
    def __init__(self):
        self.editor_util = unreal.EditorUtilityLibrary()
        self.control_rig_lib = unreal.ControlRigLibrary()
        self.animation_lib = unreal.AnimationLibrary()
        self.skeletal_mesh_lib = unreal.SkeletalMeshLibrary()
        self.asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
        
    def create_bone_hierarchy(self, bones: List[Dict[str, Any]], skeleton_path: str) -> Optional[unreal.Skeleton]:
        """Create a bone hierarchy from bone data"""
        try:
            # Create skeleton asset
            skeleton = self.asset_tools.create_asset(
                asset_name=os.path.basename(skeleton_path),
                package_path=os.path.dirname(skeleton_path),
                asset_class=unreal.Skeleton,
                factory=unreal.SkeletonFactory()
            )
            
            if not skeleton:
                print(f"Failed to create skeleton at {skeleton_path}")
                return None
                
            # Add bones to skeleton
            for bone_data in bones:
                self._add_bone_to_skeleton(skeleton, bone_data)
                
            print(f"Successfully created skeleton with {len(bones)} bones")
            return skeleton
            
        except Exception as e:
            print(f"Error creating bone hierarchy: {str(e)}")
            return None
    
    def _add_bone_to_skeleton(self, skeleton: unreal.Skeleton, bone_data: Dict[str, Any]):
        """Add a single bone to the skeleton"""
        try:
            bone_name = bone_data['name']
            parent_name = bone_data.get('parent')
            
            # Convert position and rotation
            pos = bone_data.get('position', [0, 0, 0])
            rot = bone_data.get('rotation', [0, 0, 0])
            scale = bone_data.get('scale', [1, 1, 1])
            
            position = unreal.Vector(pos[0], pos[1], pos[2])
            rotation = unreal.Rotator(rot[0], rot[1], rot[2])
            scale3d = unreal.Vector(scale[0], scale[1], scale[2])
            
            # Create transform
            transform = unreal.Transform(
                translation=position,
                rotation=rotation,
                scale3d=scale3d
            )
            
            # Add bone to skeleton
            # Note: This is a simplified version - actual implementation would
            # require more detailed skeleton manipulation using Unreal's API
            print(f"Adding bone: {bone_name} (parent: {parent_name})")
            
        except Exception as e:
            print(f"Error adding bone {bone_data.get('name', 'unknown')}: {str(e)}")
    
    def create_control_rig(self, skeleton: unreal.Skeleton, rig_name: str, 
                          controls: List[Dict[str, Any]]) -> Optional[unreal.ControlRig]:
        """Create a Control Rig from skeleton and control data"""
        try:
            # Create Control Rig asset
            control_rig_path = f"/Game/Rigs/{rig_name}_ControlRig"
            control_rig = self.asset_tools.create_asset(
                asset_name=os.path.basename(control_rig_path),
                package_path=os.path.dirname(control_rig_path),
                asset_class=unreal.ControlRig,
                factory=unreal.ControlRigFactory()
            )
            
            if not control_rig:
                print(f"Failed to create Control Rig at {control_rig_path}")
                return None
                
            # Set skeleton reference
            control_rig.set_editor_property("target_skeleton", skeleton)
            
            # Add controls
            for control_data in controls:
                self._add_control_to_rig(control_rig, control_data)
                
            print(f"Successfully created Control Rig with {len(controls)} controls")
            return control_rig
            
        except Exception as e:
            print(f"Error creating Control Rig: {str(e)}")
            return None
    
    def _add_control_to_rig(self, control_rig: unreal.ControlRig, control_data: Dict[str, Any]):
        """Add a control to the Control Rig"""
        try:
            control_name = control_data['name']
            control_type = control_data.get('type', 'fk')
            bone_name = control_data.get('bone_name')
            
            print(f"Adding control: {control_name} (type: {control_type}, bone: {bone_name})")
            
            # This would involve creating actual control objects in the Control Rig
            # The implementation would depend on Unreal's Control Rig API
            
        except Exception as e:
            print(f"Error adding control {control_data.get('name', 'unknown')}: {str(e)}")
    
    def create_control_shape(self, shape_type: ControlShape, size: float = 1.0, 
                           color: Tuple[float, float, float] = (1.0, 1.0, 1.0)) -> Dict[str, Any]:
        """Create a control shape definition"""
        shape_data = {
            'type': shape_type.value,
            'size': size,
            'color': color,
            'visible': True,
            'selectable': True
        }
        
        # Add shape-specific properties
        if shape_type == ControlShape.CIRCLE:
            shape_data.update({
                'radius': size,
                'segments': 32,
                'filled': False
            })
        elif shape_type == ControlShape.SQUARE:
            shape_data.update({
                'width': size,
                'height': size,
                'filled': False
            })
        elif shape_type == ControlShape.DIAMOND:
            shape_data.update({
                'radius': size,
                'points': 4
            })
        elif shape_type == ControlShape.ARROW:
            shape_data.update({
                'length': size,
                'head_size': size * 0.3,
                'shaft_width': size * 0.1
            })
        elif shape_type == ControlShape.SPHERE:
            shape_data.update({
                'radius': size,
                'segments': 16,
                'rings': 8
            })
        elif shape_type == ControlShape.CUBE:
            shape_data.update({
                'size': size,
                'subdivisions': 1
            })
            
        return shape_data
    
    def calculate_bone_length(self, bone1: Vector3, bone2: Vector3) -> float:
        """Calculate the length between two bone positions"""
        return (bone2 - bone1).magnitude()
    
    def calculate_bone_direction(self, bone1: Vector3, bone2: Vector3) -> Vector3:
        """Calculate the direction vector from bone1 to bone2"""
        return (bone2 - bone1).normalize()
    
    def create_ik_chain(self, start_bone: str, end_bone: str, 
                       pole_vector_bone: Optional[str] = None) -> Dict[str, Any]:
        """Create an IK chain definition"""
        ik_chain = {
            'start_bone': start_bone,
            'end_bone': end_bone,
            'pole_vector_bone': pole_vector_bone,
            'chain_length': 0.0,
            'bend_direction': Vector3(0, 0, 1),
            'stretch': True,
            'squash': True,
            'max_stretch': 1.2,
            'min_squash': 0.8
        }
        
        return ik_chain
    
    def create_fk_chain(self, bones: List[str]) -> Dict[str, Any]:
        """Create an FK chain definition"""
        fk_chain = {
            'bones': bones,
            'chain_length': len(bones),
            'auto_orient': True,
            'inherit_scale': True,
            'inherit_rotation': True
        }
        
        return fk_chain
    
    def create_spline_chain(self, bones: List[str], curve_points: List[Vector3]) -> Dict[str, Any]:
        """Create a spline chain definition"""
        spline_chain = {
            'bones': bones,
            'curve_points': [point.to_tuple() for point in curve_points],
            'curve_type': 'bezier',
            'auto_tangents': True,
            'closed_curve': False,
            'subdivisions': 10
        }
        
        return spline_chain
    
    def create_constraint(self, constraint_type: str, source_bone: str, 
                         target_bone: str, **kwargs) -> Dict[str, Any]:
        """Create a constraint definition"""
        constraint = {
            'type': constraint_type,
            'source_bone': source_bone,
            'target_bone': target_bone,
            'enabled': True,
            'weight': 1.0
        }
        
        # Add constraint-specific properties
        if constraint_type == 'parent':
            constraint.update({
                'maintain_offset': kwargs.get('maintain_offset', True),
                'translate': kwargs.get('translate', True),
                'rotate': kwargs.get('rotate', True),
                'scale': kwargs.get('scale', False)
            })
        elif constraint_type == 'orient':
            constraint.update({
                'maintain_offset': kwargs.get('maintain_offset', True),
                'offset_rotation': kwargs.get('offset_rotation', [0, 0, 0])
            })
        elif constraint_type == 'ik':
            constraint.update({
                'pole_vector': kwargs.get('pole_vector', None),
                'stretch': kwargs.get('stretch', True),
                'squash': kwargs.get('squash', True)
            })
        elif constraint_type == 'scale':
            constraint.update({
                'maintain_offset': kwargs.get('maintain_offset', True),
                'offset_scale': kwargs.get('offset_scale', [1, 1, 1])
            })
            
        return constraint
    
    def create_rig_preset(self, name: str, rig_type: str, 
                         bones: List[Dict[str, Any]], 
                         controls: List[Dict[str, Any]],
                         constraints: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Create a rig preset configuration"""
        preset = {
            'name': name,
            'rig_type': rig_type,
            'version': '1.0.0',
            'created_date': unreal.SystemLibrary.get_system_time().to_string(),
            'bones': bones,
            'controls': controls,
            'constraints': constraints,
            'metadata': {
                'description': f"{rig_type.title()} rig preset",
                'author': 'Unreal Synoptic Rigger',
                'tags': [rig_type, 'preset']
            }
        }
        
        return preset
    
    def save_rig_preset(self, preset: Dict[str, Any], filepath: str) -> bool:
        """Save a rig preset to file"""
        try:
            with open(filepath, 'w') as f:
                json.dump(preset, f, indent=2)
            print(f"Rig preset saved to: {filepath}")
            return True
        except Exception as e:
            print(f"Error saving rig preset: {str(e)}")
            return False
    
    def load_rig_preset(self, filepath: str) -> Optional[Dict[str, Any]]:
        """Load a rig preset from file"""
        try:
            with open(filepath, 'r') as f:
                preset = json.load(f)
            print(f"Rig preset loaded from: {filepath}")
            return preset
        except Exception as e:
            print(f"Error loading rig preset: {str(e)}")
            return None
    
    def validate_rig_data(self, rig_data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate rig data for errors"""
        errors = []
        
        # Check required fields
        required_fields = ['name', 'rig_type', 'bones']
        for field in required_fields:
            if field not in rig_data:
                errors.append(f"Missing required field: {field}")
        
        # Validate bones
        if 'bones' in rig_data:
            for i, bone in enumerate(rig_data['bones']):
                if 'name' not in bone:
                    errors.append(f"Bone {i} missing name")
                if 'position' not in bone:
                    errors.append(f"Bone {bone.get('name', i)} missing position")
                elif len(bone['position']) != 3:
                    errors.append(f"Bone {bone.get('name', i)} position must have 3 values")
        
        # Validate controls
        if 'controls' in rig_data:
            for i, control in enumerate(rig_data['controls']):
                if 'name' not in control:
                    errors.append(f"Control {i} missing name")
                if 'type' not in control:
                    errors.append(f"Control {control.get('name', i)} missing type")
        
        return len(errors) == 0, errors
    
    def optimize_rig(self, rig_data: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize rig data for better performance"""
        optimized = rig_data.copy()
        
        # Remove unused bones
        if 'bones' in optimized:
            used_bones = set()
            for control in optimized.get('controls', []):
                if 'bone_name' in control:
                    used_bones.add(control['bone_name'])
            
            optimized['bones'] = [
                bone for bone in optimized['bones']
                if bone['name'] in used_bones or bone.get('type') == 'root'
            ]
        
        # Optimize constraints
        if 'constraints' in optimized:
            # Remove duplicate constraints
            seen_constraints = set()
            unique_constraints = []
            for constraint in optimized['constraints']:
                key = (constraint.get('type'), constraint.get('source_bone'), constraint.get('target_bone'))
                if key not in seen_constraints:
                    seen_constraints.add(key)
                    unique_constraints.append(constraint)
            optimized['constraints'] = unique_constraints
        
        return optimized
    
    def generate_rig_documentation(self, rig_data: Dict[str, Any]) -> str:
        """Generate documentation for a rig"""
        doc = f"# {rig_data.get('name', 'Unnamed Rig')} Documentation\n\n"
        
        doc += f"**Rig Type:** {rig_data.get('rig_type', 'Unknown')}\n"
        doc += f"**Version:** {rig_data.get('version', '1.0.0')}\n"
        doc += f"**Created:** {rig_data.get('created_date', 'Unknown')}\n\n"
        
        # Bones section
        if 'bones' in rig_data:
            doc += f"## Bones ({len(rig_data['bones'])})\n\n"
            for bone in rig_data['bones']:
                doc += f"- **{bone['name']}**\n"
                if 'parent' in bone:
                    doc += f"  - Parent: {bone['parent']}\n"
                if 'type' in bone:
                    doc += f"  - Type: {bone['type']}\n"
                if 'position' in bone:
                    pos = bone['position']
                    doc += f"  - Position: ({pos[0]:.3f}, {pos[1]:.3f}, {pos[2]:.3f})\n"
                doc += "\n"
        
        # Controls section
        if 'controls' in rig_data:
            doc += f"## Controls ({len(rig_data['controls'])})\n\n"
            for control in rig_data['controls']:
                doc += f"- **{control['name']}**\n"
                if 'type' in control:
                    doc += f"  - Type: {control['type']}\n"
                if 'bone_name' in control:
                    doc += f"  - Target Bone: {control['bone_name']}\n"
                if 'shape' in control:
                    doc += f"  - Shape: {control['shape']}\n"
                doc += "\n"
        
        # Constraints section
        if 'constraints' in rig_data:
            doc += f"## Constraints ({len(rig_data['constraints'])})\n\n"
            for constraint in rig_data['constraints']:
                doc += f"- **{constraint.get('type', 'Unknown')}**\n"
                if 'source_bone' in constraint:
                    doc += f"  - Source: {constraint['source_bone']}\n"
                if 'target_bone' in constraint:
                    doc += f"  - Target: {constraint['target_bone']}\n"
                doc += "\n"
        
        return doc
    
    def export_rig_to_fbx(self, rig_data: Dict[str, Any], filepath: str) -> bool:
        """Export rig to FBX format"""
        try:
            # This would implement FBX export functionality
            # For now, we'll just create a placeholder
            print(f"Exporting rig to FBX: {filepath}")
            print("FBX export functionality would be implemented here")
            return True
        except Exception as e:
            print(f"Error exporting to FBX: {str(e)}")
            return False
    
    def import_rig_from_fbx(self, filepath: str) -> Optional[Dict[str, Any]]:
        """Import rig from FBX format"""
        try:
            # This would implement FBX import functionality
            print(f"Importing rig from FBX: {filepath}")
            print("FBX import functionality would be implemented here")
            return None
        except Exception as e:
            print(f"Error importing from FBX: {str(e)}")
            return None

def main():
    """Main entry point for the rigging utils"""
    print("Unreal Engine Rigging Utilities")
    print("=" * 40)
    
    # Create utils instance
    utils = UnrealRiggingUtils()
    
    # Example: Create a simple biped rig
    biped_bones = [
        {
            'name': 'root',
            'parent': None,
            'position': [0, 0, 0],
            'rotation': [0, 0, 0],
            'type': 'root'
        },
        {
            'name': 'pelvis',
            'parent': 'root',
            'position': [0, 0, 0],
            'rotation': [0, 0, 0],
            'type': 'pelvis'
        },
        {
            'name': 'spine_01',
            'parent': 'pelvis',
            'position': [0, 0, 10],
            'rotation': [0, 0, 0],
            'type': 'spine'
        }
    ]
    
    # Create rig preset
    preset = utils.create_rig_preset(
        name="Simple Biped",
        rig_type="biped",
        bones=biped_bones,
        controls=[],
        constraints=[]
    )
    
    # Save preset
    utils.save_rig_preset(preset, "/Users/markg/Documents/simple_biped_preset.json")
    
    # Generate documentation
    doc = utils.generate_rig_documentation(preset)
    with open("/Users/markg/Documents/simple_biped_docs.md", 'w') as f:
        f.write(doc)
    
    print("Example rig preset created and saved!")

if __name__ == "__main__":
    main()
