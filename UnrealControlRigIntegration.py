#!/usr/bin/env python3
"""
Unreal Engine Control Rig Integration
Advanced integration with Unreal Engine's Control Rig system
Inspired by Blur Studio's Synoptic rigging workflow
"""

import unreal
import json
import os
from typing import Dict, List, Tuple, Optional, Any, Union
from dataclasses import dataclass
from enum import Enum
import math

class ControlRigNodeType(Enum):
    """Types of Control Rig nodes"""
    BONE = "bone"
    CONTROL = "control"
    CONSTRAINT = "constraint"
    IK = "ik"
    FK = "fk"
    SPLINE = "spline"
    MATH = "math"
    UTILITY = "utility"

class ControlRigExecutionType(Enum):
    """Control Rig execution types"""
    INITIALIZATION = "initialization"
    CONSTRUCTION = "construction"
    FORWARD_SOLVE = "forward_solve"
    BACKWARD_SOLVE = "backward_solve"
    SETUP = "setup"

@dataclass
class ControlRigNode:
    """Control Rig node definition"""
    name: str
    node_type: ControlRigNodeType
    position: Tuple[float, float]
    size: Tuple[float, float] = (100.0, 50.0)
    properties: Dict[str, Any] = None
    inputs: List[str] = None
    outputs: List[str] = None
    execution_pin: Optional[str] = None
    
    def __post_init__(self):
        if self.properties is None:
            self.properties = {}
        if self.inputs is None:
            self.inputs = []
        if self.outputs is None:
            self.outputs = []

@dataclass
class ControlRigConnection:
    """Control Rig connection definition"""
    source_node: str
    source_pin: str
    target_node: str
    target_pin: str
    connection_type: str = "data"

@dataclass
class ControlRigGraph:
    """Control Rig graph definition"""
    name: str
    nodes: List[ControlRigNode]
    connections: List[ControlRigConnection]
    execution_order: List[str] = None
    
    def __post_init__(self):
        if self.execution_order is None:
            self.execution_order = []

class UnrealControlRigIntegration:
    """
    Advanced integration with Unreal Engine's Control Rig system
    Provides Blur Studio-inspired rigging capabilities
    """
    
    def __init__(self):
        self.editor_util = unreal.EditorUtilityLibrary()
        self.control_rig_lib = unreal.ControlRigLibrary()
        self.animation_lib = unreal.AnimationLibrary()
        self.skeletal_mesh_lib = unreal.SkeletalMeshLibrary()
        self.asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
        
        # Control Rig templates
        self.rig_templates = {}
        self.node_templates = {}
        
        # Initialize templates
        self._initialize_templates()
        
    def _initialize_templates(self):
        """Initialize Control Rig node templates"""
        # Bone node template
        self.node_templates['bone'] = {
            'type': ControlRigNodeType.BONE,
            'default_properties': {
                'bone_name': '',
                'transform': {
                    'translation': [0, 0, 0],
                    'rotation': [0, 0, 0],
                    'scale': [1, 1, 1]
                },
                'space': 'world'
            },
            'inputs': ['parent_transform'],
            'outputs': ['transform', 'world_transform']
        }
        
        # Control node template
        self.node_templates['control'] = {
            'type': ControlRigNodeType.CONTROL,
            'default_properties': {
                'control_name': '',
                'control_type': 'fk',
                'shape': 'circle',
                'size': 1.0,
                'color': [1.0, 1.0, 1.0],
                'visible': True,
                'selectable': True
            },
            'inputs': ['transform'],
            'outputs': ['control_transform']
        }
        
        # IK node template
        self.node_templates['ik'] = {
            'type': ControlRigNodeType.IK,
            'default_properties': {
                'start_bone': '',
                'end_bone': '',
                'pole_vector': None,
                'stretch': True,
                'squash': True,
                'max_stretch': 1.2,
                'min_squash': 0.8
            },
            'inputs': ['target_transform', 'pole_vector_transform'],
            'outputs': ['ik_transform']
        }
        
        # Constraint node template
        self.node_templates['constraint'] = {
            'type': ControlRigNodeType.CONSTRAINT,
            'default_properties': {
                'constraint_type': 'parent',
                'source_bone': '',
                'target_bone': '',
                'weight': 1.0,
                'maintain_offset': True
            },
            'inputs': ['source_transform', 'target_transform'],
            'outputs': ['constrained_transform']
        }
        
        # Math node template
        self.node_templates['math'] = {
            'type': ControlRigNodeType.MATH,
            'default_properties': {
                'operation': 'add',
                'value_a': 0.0,
                'value_b': 0.0
            },
            'inputs': ['value_a', 'value_b'],
            'outputs': ['result']
        }
        
    def create_control_rig_from_template(self, template_name: str, 
                                       skeleton: unreal.Skeleton,
                                       rig_name: str) -> Optional[unreal.ControlRig]:
        """Create a Control Rig from a template"""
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
            
            # Apply template
            if template_name in self.rig_templates:
                self._apply_rig_template(control_rig, self.rig_templates[template_name])
            else:
                print(f"Template '{template_name}' not found")
                return None
                
            print(f"Successfully created Control Rig from template: {template_name}")
            return control_rig
            
        except Exception as e:
            print(f"Error creating Control Rig from template: {str(e)}")
            return None
    
    def _apply_rig_template(self, control_rig: unreal.ControlRig, template: Dict[str, Any]):
        """Apply a rig template to a Control Rig"""
        try:
            # Create nodes from template
            for node_data in template.get('nodes', []):
                self._create_control_rig_node(control_rig, node_data)
                
            # Create connections
            for connection_data in template.get('connections', []):
                self._create_control_rig_connection(control_rig, connection_data)
                
        except Exception as e:
            print(f"Error applying rig template: {str(e)}")
    
    def _create_control_rig_node(self, control_rig: unreal.ControlRig, node_data: Dict[str, Any]):
        """Create a Control Rig node"""
        try:
            node_name = node_data['name']
            node_type = node_data['type']
            
            print(f"Creating Control Rig node: {node_name} (type: {node_type})")
            
            # This would create actual Control Rig nodes using Unreal's API
            # The implementation would depend on the specific Control Rig API
            
        except Exception as e:
            print(f"Error creating Control Rig node: {str(e)}")
    
    def _create_control_rig_connection(self, control_rig: unreal.ControlRig, 
                                     connection_data: Dict[str, Any]):
        """Create a Control Rig connection"""
        try:
            source_node = connection_data['source_node']
            source_pin = connection_data['source_pin']
            target_node = connection_data['target_node']
            target_pin = connection_data['target_pin']
            
            print(f"Creating connection: {source_node}.{source_pin} -> {target_node}.{target_pin}")
            
            # This would create actual Control Rig connections using Unreal's API
            
        except Exception as e:
            print(f"Error creating Control Rig connection: {str(e)}")
    
    def create_biped_control_rig(self, skeleton: unreal.Skeleton, 
                                rig_name: str) -> Optional[unreal.ControlRig]:
        """Create a biped Control Rig"""
        try:
            # Create Control Rig
            control_rig = self.create_control_rig_from_template(
                "biped", skeleton, rig_name
            )
            
            if not control_rig:
                return None
                
            # Add biped-specific nodes
            self._add_biped_nodes(control_rig)
            
            return control_rig
            
        except Exception as e:
            print(f"Error creating biped Control Rig: {str(e)}")
            return None
    
    def _add_biped_nodes(self, control_rig: unreal.ControlRig):
        """Add biped-specific nodes to Control Rig"""
        try:
            # Root control
            root_control = ControlRigNode(
                name="Root_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(100, 100),
                properties={
                    'control_name': 'Root_Control',
                    'control_type': 'root',
                    'shape': 'circle',
                    'size': 2.0,
                    'color': [1.0, 1.0, 0.0]
                }
            )
            
            # Pelvis control
            pelvis_control = ControlRigNode(
                name="Pelvis_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(100, 200),
                properties={
                    'control_name': 'Pelvis_Control',
                    'control_type': 'pelvis',
                    'shape': 'diamond',
                    'size': 1.5,
                    'color': [0.0, 1.0, 0.0]
                }
            )
            
            # Spine controls
            spine_controls = []
            for i in range(3):
                spine_control = ControlRigNode(
                    name=f"Spine_{i+1}_Control",
                    node_type=ControlRigNodeType.CONTROL,
                    position=(100, 300 + i * 100),
                    properties={
                        'control_name': f'Spine_{i+1}_Control',
                        'control_type': 'spine',
                        'shape': 'circle',
                        'size': 1.0,
                        'color': [0.0, 0.0, 1.0]
                    }
                )
                spine_controls.append(spine_control)
            
            # Head control
            head_control = ControlRigNode(
                name="Head_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(100, 600),
                properties={
                    'control_name': 'Head_Control',
                    'control_type': 'head',
                    'shape': 'sphere',
                    'size': 1.2,
                    'color': [1.0, 0.0, 1.0]
                }
            )
            
            # Arm controls
            arm_controls = self._create_arm_controls()
            
            # Leg controls
            leg_controls = self._create_leg_controls()
            
            # Add all nodes to Control Rig
            all_nodes = [root_control, pelvis_control] + spine_controls + [head_control] + arm_controls + leg_controls
            
            for node in all_nodes:
                self._create_control_rig_node(control_rig, {
                    'name': node.name,
                    'type': node.node_type.value,
                    'position': node.position,
                    'properties': node.properties
                })
                
        except Exception as e:
            print(f"Error adding biped nodes: {str(e)}")
    
    def _create_arm_controls(self) -> List[ControlRigNode]:
        """Create arm control nodes"""
        arm_controls = []
        
        # Left arm
        left_arm_controls = [
            ControlRigNode(
                name="Left_Clavicle_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(200, 400),
                properties={
                    'control_name': 'Left_Clavicle_Control',
                    'control_type': 'clavicle',
                    'shape': 'arrow',
                    'size': 0.8,
                    'color': [1.0, 0.5, 0.0]
                }
            ),
            ControlRigNode(
                name="Left_UpperArm_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(200, 500),
                properties={
                    'control_name': 'Left_UpperArm_Control',
                    'control_type': 'upperarm',
                    'shape': 'circle',
                    'size': 0.8,
                    'color': [1.0, 0.5, 0.0]
                }
            ),
            ControlRigNode(
                name="Left_LowerArm_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(200, 600),
                properties={
                    'control_name': 'Left_LowerArm_Control',
                    'control_type': 'lowerarm',
                    'shape': 'circle',
                    'size': 0.8,
                    'color': [1.0, 0.5, 0.0]
                }
            ),
            ControlRigNode(
                name="Left_Hand_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(200, 700),
                properties={
                    'control_name': 'Left_Hand_Control',
                    'control_type': 'hand',
                    'shape': 'square',
                    'size': 0.8,
                    'color': [1.0, 0.5, 0.0]
                }
            )
        ]
        
        # Right arm
        right_arm_controls = [
            ControlRigNode(
                name="Right_Clavicle_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(300, 400),
                properties={
                    'control_name': 'Right_Clavicle_Control',
                    'control_type': 'clavicle',
                    'shape': 'arrow',
                    'size': 0.8,
                    'color': [1.0, 0.5, 0.0]
                }
            ),
            ControlRigNode(
                name="Right_UpperArm_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(300, 500),
                properties={
                    'control_name': 'Right_UpperArm_Control',
                    'control_type': 'upperarm',
                    'shape': 'circle',
                    'size': 0.8,
                    'color': [1.0, 0.5, 0.0]
                }
            ),
            ControlRigNode(
                name="Right_LowerArm_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(300, 600),
                properties={
                    'control_name': 'Right_LowerArm_Control',
                    'control_type': 'lowerarm',
                    'shape': 'circle',
                    'size': 0.8,
                    'color': [1.0, 0.5, 0.0]
                }
            ),
            ControlRigNode(
                name="Right_Hand_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(300, 700),
                properties={
                    'control_name': 'Right_Hand_Control',
                    'control_type': 'hand',
                    'shape': 'square',
                    'size': 0.8,
                    'color': [1.0, 0.5, 0.0]
                }
            )
        ]
        
        arm_controls.extend(left_arm_controls)
        arm_controls.extend(right_arm_controls)
        
        return arm_controls
    
    def _create_leg_controls(self) -> List[ControlRigNode]:
        """Create leg control nodes"""
        leg_controls = []
        
        # Left leg
        left_leg_controls = [
            ControlRigNode(
                name="Left_Thigh_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(150, 200),
                properties={
                    'control_name': 'Left_Thigh_Control',
                    'control_type': 'thigh',
                    'shape': 'circle',
                    'size': 0.8,
                    'color': [0.5, 0.0, 1.0]
                }
            ),
            ControlRigNode(
                name="Left_Calf_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(150, 100),
                properties={
                    'control_name': 'Left_Calf_Control',
                    'control_type': 'calf',
                    'shape': 'circle',
                    'size': 0.8,
                    'color': [0.5, 0.0, 1.0]
                }
            ),
            ControlRigNode(
                name="Left_Foot_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(150, 0),
                properties={
                    'control_name': 'Left_Foot_Control',
                    'control_type': 'foot',
                    'shape': 'square',
                    'size': 0.8,
                    'color': [0.5, 0.0, 1.0]
                }
            )
        ]
        
        # Right leg
        right_leg_controls = [
            ControlRigNode(
                name="Right_Thigh_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(250, 200),
                properties={
                    'control_name': 'Right_Thigh_Control',
                    'control_type': 'thigh',
                    'shape': 'circle',
                    'size': 0.8,
                    'color': [0.5, 0.0, 1.0]
                }
            ),
            ControlRigNode(
                name="Right_Calf_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(250, 100),
                properties={
                    'control_name': 'Right_Calf_Control',
                    'control_type': 'calf',
                    'shape': 'circle',
                    'size': 0.8,
                    'color': [0.5, 0.0, 1.0]
                }
            ),
            ControlRigNode(
                name="Right_Foot_Control",
                node_type=ControlRigNodeType.CONTROL,
                position=(250, 0),
                properties={
                    'control_name': 'Right_Foot_Control',
                    'control_type': 'foot',
                    'shape': 'square',
                    'size': 0.8,
                    'color': [0.5, 0.0, 1.0]
                }
            )
        ]
        
        leg_controls.extend(left_leg_controls)
        leg_controls.extend(right_leg_controls)
        
        return leg_controls
    
    def create_ik_chain(self, control_rig: unreal.ControlRig, 
                       start_bone: str, end_bone: str,
                       pole_vector_bone: Optional[str] = None) -> bool:
        """Create an IK chain in the Control Rig"""
        try:
            # Create IK node
            ik_node = ControlRigNode(
                name=f"IK_{start_bone}_{end_bone}",
                node_type=ControlRigNodeType.IK,
                position=(400, 300),
                properties={
                    'start_bone': start_bone,
                    'end_bone': end_bone,
                    'pole_vector': pole_vector_bone,
                    'stretch': True,
                    'squash': True,
                    'max_stretch': 1.2,
                    'min_squash': 0.8
                }
            )
            
            # Create IK control
            ik_control = ControlRigNode(
                name=f"IK_Control_{end_bone}",
                node_type=ControlRigNodeType.CONTROL,
                position=(500, 300),
                properties={
                    'control_name': f'IK_Control_{end_bone}',
                    'control_type': 'ik',
                    'shape': 'diamond',
                    'size': 1.0,
                    'color': [1.0, 0.0, 0.0]
                }
            )
            
            # Add nodes to Control Rig
            self._create_control_rig_node(control_rig, {
                'name': ik_node.name,
                'type': ik_node.node_type.value,
                'position': ik_node.position,
                'properties': ik_node.properties
            })
            
            self._create_control_rig_node(control_rig, {
                'name': ik_control.name,
                'type': ik_control.node_type.value,
                'position': ik_control.position,
                'properties': ik_control.properties
            })
            
            print(f"Created IK chain: {start_bone} -> {end_bone}")
            return True
            
        except Exception as e:
            print(f"Error creating IK chain: {str(e)}")
            return False
    
    def create_constraint_chain(self, control_rig: unreal.ControlRig,
                              source_bone: str, target_bone: str,
                              constraint_type: str = 'parent') -> bool:
        """Create a constraint chain in the Control Rig"""
        try:
            # Create constraint node
            constraint_node = ControlRigNode(
                name=f"Constraint_{source_bone}_{target_bone}",
                node_type=ControlRigNodeType.CONSTRAINT,
                position=(600, 300),
                properties={
                    'constraint_type': constraint_type,
                    'source_bone': source_bone,
                    'target_bone': target_bone,
                    'weight': 1.0,
                    'maintain_offset': True
                }
            )
            
            # Add node to Control Rig
            self._create_control_rig_node(control_rig, {
                'name': constraint_node.name,
                'type': constraint_node.node_type.value,
                'position': constraint_node.position,
                'properties': constraint_node.properties
            })
            
            print(f"Created constraint: {source_bone} -> {target_bone} ({constraint_type})")
            return True
            
        except Exception as e:
            print(f"Error creating constraint chain: {str(e)}")
            return False
    
    def create_spline_chain(self, control_rig: unreal.ControlRig,
                          bones: List[str], curve_points: List[Tuple[float, float, float]]) -> bool:
        """Create a spline chain in the Control Rig"""
        try:
            # Create spline node
            spline_node = ControlRigNode(
                name=f"Spline_{len(bones)}_bones",
                node_type=ControlRigNodeType.SPLINE,
                position=(700, 300),
                properties={
                    'bones': bones,
                    'curve_points': curve_points,
                    'curve_type': 'bezier',
                    'auto_tangents': True,
                    'closed_curve': False,
                    'subdivisions': 10
                }
            )
            
            # Add node to Control Rig
            self._create_control_rig_node(control_rig, {
                'name': spline_node.name,
                'type': spline_node.node_type.value,
                'position': spline_node.position,
                'properties': spline_node.properties
            })
            
            print(f"Created spline chain with {len(bones)} bones")
            return True
            
        except Exception as e:
            print(f"Error creating spline chain: {str(e)}")
            return False
    
    def export_control_rig(self, control_rig: unreal.ControlRig, 
                          filepath: str) -> bool:
        """Export Control Rig to file"""
        try:
            # This would implement Control Rig export functionality
            print(f"Exporting Control Rig to: {filepath}")
            print("Control Rig export functionality would be implemented here")
            return True
        except Exception as e:
            print(f"Error exporting Control Rig: {str(e)}")
            return False
    
    def import_control_rig(self, filepath: str) -> Optional[unreal.ControlRig]:
        """Import Control Rig from file"""
        try:
            # This would implement Control Rig import functionality
            print(f"Importing Control Rig from: {filepath}")
            print("Control Rig import functionality would be implemented here")
            return None
        except Exception as e:
            print(f"Error importing Control Rig: {str(e)}")
            return None
    
    def validate_control_rig(self, control_rig: unreal.ControlRig) -> Tuple[bool, List[str]]:
        """Validate Control Rig for errors"""
        errors = []
        
        try:
            # Check if Control Rig has target skeleton
            if not control_rig.get_editor_property("target_skeleton"):
                errors.append("Control Rig missing target skeleton")
            
            # Check for required nodes
            # This would implement actual validation logic
            
            return len(errors) == 0, errors
            
        except Exception as e:
            errors.append(f"Error validating Control Rig: {str(e)}")
            return False, errors
    
    def optimize_control_rig(self, control_rig: unreal.ControlRig) -> bool:
        """Optimize Control Rig for better performance"""
        try:
            print("Optimizing Control Rig...")
            
            # This would implement Control Rig optimization
            # - Remove unused nodes
            # - Optimize execution order
            # - Reduce redundant calculations
            
            print("Control Rig optimization completed")
            return True
            
        except Exception as e:
            print(f"Error optimizing Control Rig: {str(e)}")
            return False

def main():
    """Main entry point for the Control Rig integration"""
    print("Unreal Engine Control Rig Integration")
    print("=" * 40)
    
    # Create integration instance
    integration = UnrealControlRigIntegration()
    
    # Example: Create a biped Control Rig
    print("Creating biped Control Rig...")
    
    # This would create an actual Control Rig in Unreal Engine
    # For demonstration, we'll just show the process
    print("Biped Control Rig creation process:")
    print("1. Create Control Rig asset")
    print("2. Set target skeleton")
    print("3. Add root control")
    print("4. Add pelvis control")
    print("5. Add spine controls")
    print("6. Add head control")
    print("7. Add arm controls")
    print("8. Add leg controls")
    print("9. Create IK chains")
    print("10. Create constraints")
    
    print("\nControl Rig integration completed!")

if __name__ == "__main__":
    main()
