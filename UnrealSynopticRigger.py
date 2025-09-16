#!/usr/bin/env python3
"""
Unreal Engine Synoptic Rigger
Inspired by Blur Studio's Synoptic rigging system
A comprehensive rigging tool for Unreal Engine with a user-friendly interface
"""

import unreal
import json
import os
import sys
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from enum import Enum

class RigType(Enum):
    """Types of rigs that can be created"""
    BIPED = "biped"
    QUADRUPED = "quadruped"
    BIRD = "bird"
    FISH = "fish"
    CUSTOM = "custom"

class ControlType(Enum):
    """Types of controls available"""
    FK = "fk"
    IK = "ik"
    SPLINE = "spline"
    CUSTOM = "custom"

@dataclass
class BoneInfo:
    """Information about a bone in the rig"""
    name: str
    parent: Optional[str]
    position: Tuple[float, float, float]
    rotation: Tuple[float, float, float]
    scale: Tuple[float, float, float] = (1.0, 1.0, 1.0)
    bone_type: str = "normal"
    control_type: ControlType = ControlType.FK

@dataclass
class RigPreset:
    """Preset configuration for different rig types"""
    name: str
    rig_type: RigType
    bones: List[BoneInfo]
    controls: Dict[str, Any]
    constraints: List[Dict[str, Any]]

class UnrealSynopticRigger:
    """
    Main class for the Unreal Engine Synoptic Rigger
    Provides a Blur Studio-inspired interface for rigging operations
    """
    
    def __init__(self):
        self.editor_util = unreal.EditorUtilityLibrary()
        self.control_rig_lib = unreal.ControlRigLibrary()
        self.animation_lib = unreal.AnimationLibrary()
        self.skeletal_mesh_lib = unreal.SkeletalMeshLibrary()
        
        # Current rig data
        self.current_rig = None
        self.current_skeleton = None
        self.rig_presets = {}
        self.control_rigs = {}
        
        # Load presets
        self._load_rig_presets()
        
    def _load_rig_presets(self):
        """Load predefined rig presets"""
        # Biped preset
        biped_bones = [
            BoneInfo("root", None, (0, 0, 0), (0, 0, 0), bone_type="root"),
            BoneInfo("pelvis", "root", (0, 0, 0), (0, 0, 0), bone_type="pelvis"),
            BoneInfo("spine_01", "pelvis", (0, 0, 10), (0, 0, 0), bone_type="spine"),
            BoneInfo("spine_02", "spine_01", (0, 0, 10), (0, 0, 0), bone_type="spine"),
            BoneInfo("spine_03", "spine_02", (0, 0, 10), (0, 0, 0), bone_type="spine"),
            BoneInfo("neck_01", "spine_03", (0, 0, 8), (0, 0, 0), bone_type="neck"),
            BoneInfo("head", "neck_01", (0, 0, 8), (0, 0, 0), bone_type="head"),
            
            # Left arm
            BoneInfo("clavicle_l", "spine_03", (-3, 0, 8), (0, 0, 0), bone_type="clavicle"),
            BoneInfo("upperarm_l", "clavicle_l", (-8, 0, 0), (0, 0, 0), bone_type="upperarm"),
            BoneInfo("lowerarm_l", "upperarm_l", (-8, 0, 0), (0, 0, 0), bone_type="lowerarm"),
            BoneInfo("hand_l", "lowerarm_l", (-6, 0, 0), (0, 0, 0), bone_type="hand"),
            
            # Right arm
            BoneInfo("clavicle_r", "spine_03", (3, 0, 8), (0, 0, 0), bone_type="clavicle"),
            BoneInfo("upperarm_r", "clavicle_r", (8, 0, 0), (0, 0, 0), bone_type="upperarm"),
            BoneInfo("lowerarm_r", "upperarm_r", (8, 0, 0), (0, 0, 0), bone_type="lowerarm"),
            BoneInfo("hand_r", "lowerarm_r", (6, 0, 0), (0, 0, 0), bone_type="hand"),
            
            # Left leg
            BoneInfo("thigh_l", "pelvis", (-3, 0, -10), (0, 0, 0), bone_type="thigh"),
            BoneInfo("calf_l", "thigh_l", (0, 0, -10), (0, 0, 0), bone_type="calf"),
            BoneInfo("foot_l", "calf_l", (0, 0, -8), (0, 0, 0), bone_type="foot"),
            
            # Right leg
            BoneInfo("thigh_r", "pelvis", (3, 0, -10), (0, 0, 0), bone_type="thigh"),
            BoneInfo("calf_r", "thigh_r", (0, 0, -10), (0, 0, 0), bone_type="calf"),
            BoneInfo("foot_r", "calf_r", (0, 0, -8), (0, 0, 0), bone_type="foot"),
        ]
        
        self.rig_presets["biped"] = RigPreset(
            name="Biped",
            rig_type=RigType.BIPED,
            bones=biped_bones,
            controls={
                "root_ctrl": {"type": "root", "size": 2.0, "color": (1.0, 1.0, 0.0)},
                "pelvis_ctrl": {"type": "pelvis", "size": 1.5, "color": (0.0, 1.0, 0.0)},
                "spine_ctrl": {"type": "spine", "size": 1.0, "color": (0.0, 0.0, 1.0)},
                "head_ctrl": {"type": "head", "size": 1.2, "color": (1.0, 0.0, 1.0)},
                "arm_ctrl": {"type": "arm", "size": 0.8, "color": (1.0, 0.5, 0.0)},
                "leg_ctrl": {"type": "leg", "size": 0.8, "color": (0.5, 0.0, 1.0)},
            },
            constraints=[]
        )
        
    def create_synoptic_interface(self):
        """Create the main synoptic-style interface"""
        # This would create a custom UI widget in Unreal Engine
        # For now, we'll use console output to simulate the interface
        print("=" * 60)
        print("UNREAL ENGINE SYNOPTIC RIGGER")
        print("Inspired by Blur Studio's Synoptic System")
        print("=" * 60)
        print()
        
        while True:
            self._display_main_menu()
            choice = input("Enter your choice (1-8): ").strip()
            
            if choice == "1":
                self._create_new_rig()
            elif choice == "2":
                self._load_existing_rig()
            elif choice == "3":
                self._edit_rig()
            elif choice == "4":
                self._add_controls()
            elif choice == "5":
                self._setup_constraints()
            elif choice == "6":
                self._export_rig()
            elif choice == "7":
                self._rig_presets_menu()
            elif choice == "8":
                print("Exiting Unreal Synoptic Rigger...")
                break
            else:
                print("Invalid choice. Please try again.")
                
    def _display_main_menu(self):
        """Display the main menu"""
        print("\n" + "=" * 40)
        print("MAIN MENU")
        print("=" * 40)
        print("1. Create New Rig")
        print("2. Load Existing Rig")
        print("3. Edit Current Rig")
        print("4. Add Controls")
        print("5. Setup Constraints")
        print("6. Export Rig")
        print("7. Rig Presets")
        print("8. Exit")
        print("=" * 40)
        
    def _create_new_rig(self):
        """Create a new rig from scratch or preset"""
        print("\n" + "=" * 40)
        print("CREATE NEW RIG")
        print("=" * 40)
        print("1. Create from Preset")
        print("2. Create Custom Rig")
        print("3. Back to Main Menu")
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            self._create_from_preset()
        elif choice == "2":
            self._create_custom_rig()
        elif choice == "3":
            return
        else:
            print("Invalid choice.")
            
    def _create_from_preset(self):
        """Create a rig from a predefined preset"""
        print("\nAvailable Presets:")
        for i, (key, preset) in enumerate(self.rig_presets.items(), 1):
            print(f"{i}. {preset.name} ({preset.rig_type.value})")
            
        try:
            choice = int(input("Select preset (number): ")) - 1
            preset_keys = list(self.rig_presets.keys())
            if 0 <= choice < len(preset_keys):
                preset = self.rig_presets[preset_keys[choice]]
                self._build_rig_from_preset(preset)
            else:
                print("Invalid preset selection.")
        except ValueError:
            print("Please enter a valid number.")
            
    def _create_custom_rig(self):
        """Create a custom rig"""
        print("\nCreating custom rig...")
        rig_name = input("Enter rig name: ").strip()
        if not rig_name:
            print("Rig name cannot be empty.")
            return
            
        # Create custom rig structure
        bones = []
        print("\nAdd bones to your rig:")
        print("Enter bone information (press Enter with empty name to finish)")
        
        while True:
            bone_name = input("Bone name: ").strip()
            if not bone_name:
                break
                
            parent_name = input("Parent bone name (or 'None' for root): ").strip()
            if parent_name.lower() == 'none':
                parent_name = None
                
            try:
                x = float(input("X position: "))
                y = float(input("Y position: "))
                z = float(input("Z position: "))
                position = (x, y, z)
                
                rx = float(input("X rotation: "))
                ry = float(input("Y rotation: "))
                rz = float(input("Z rotation: "))
                rotation = (rx, ry, rz)
                
                bone = BoneInfo(bone_name, parent_name, position, rotation)
                bones.append(bone)
                print(f"Added bone: {bone_name}")
                
            except ValueError:
                print("Invalid input. Please enter valid numbers.")
                
        if bones:
            custom_preset = RigPreset(
                name=rig_name,
                rig_type=RigType.CUSTOM,
                bones=bones,
                controls={},
                constraints=[]
            )
            self._build_rig_from_preset(custom_preset)
        else:
            print("No bones added. Rig creation cancelled.")
            
    def _build_rig_from_preset(self, preset: RigPreset):
        """Build a rig from a preset configuration"""
        print(f"\nBuilding {preset.name} rig...")
        
        try:
            # Create skeleton asset
            skeleton_path = f"/Game/Rigs/{preset.name}_Skeleton"
            skeleton = self._create_skeleton_asset(preset.bones, skeleton_path)
            
            if skeleton:
                self.current_skeleton = skeleton
                self.current_rig = preset
                print(f"Successfully created {preset.name} rig!")
                print(f"Skeleton saved to: {skeleton_path}")
            else:
                print("Failed to create skeleton.")
                
        except Exception as e:
            print(f"Error creating rig: {str(e)}")
            
    def _create_skeleton_asset(self, bones: List[BoneInfo], path: str) -> Optional[unreal.Skeleton]:
        """Create a skeleton asset from bone information"""
        try:
            # This is a simplified version - in practice, you'd use Unreal's
            # skeleton creation API more extensively
            print(f"Creating skeleton at: {path}")
            
            # Create the skeleton asset
            skeleton = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
                asset_name=os.path.basename(path),
                package_path=os.path.dirname(path),
                asset_class=unreal.Skeleton,
                factory=unreal.SkeletonFactory()
            )
            
            if skeleton:
                # Add bones to skeleton
                for bone in bones:
                    self._add_bone_to_skeleton(skeleton, bone)
                    
            return skeleton
            
        except Exception as e:
            print(f"Error creating skeleton: {str(e)}")
            return None
            
    def _add_bone_to_skeleton(self, skeleton: unreal.Skeleton, bone: BoneInfo):
        """Add a bone to the skeleton"""
        try:
            # Convert position and rotation to Unreal vectors
            position = unreal.Vector(bone.position[0], bone.position[1], bone.position[2])
            rotation = unreal.Rotator(bone.rotation[0], bone.rotation[1], bone.rotation[2])
            
            # Add bone to skeleton
            # Note: This is a simplified version - actual implementation would
            # require more detailed skeleton manipulation
            print(f"Adding bone: {bone.name} at position {position}")
            
        except Exception as e:
            print(f"Error adding bone {bone.name}: {str(e)}")
            
    def _load_existing_rig(self):
        """Load an existing rig"""
        print("\n" + "=" * 40)
        print("LOAD EXISTING RIG")
        print("=" * 40)
        
        # In a real implementation, this would browse for existing rig files
        print("Loading existing rig functionality would be implemented here.")
        print("This would involve:")
        print("- Browsing for .uasset files")
        print("- Loading skeleton data")
        print("- Restoring rig configuration")
        
    def _edit_rig(self):
        """Edit the current rig"""
        if not self.current_rig:
            print("No rig loaded. Please create or load a rig first.")
            return
            
        print(f"\nEditing rig: {self.current_rig.name}")
        print("1. Add Bone")
        print("2. Remove Bone")
        print("3. Modify Bone")
        print("4. Back to Main Menu")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            self._add_bone_to_rig()
        elif choice == "2":
            self._remove_bone_from_rig()
        elif choice == "3":
            self._modify_bone_in_rig()
        elif choice == "4":
            return
        else:
            print("Invalid choice.")
            
    def _add_bone_to_rig(self):
        """Add a new bone to the current rig"""
        print("\nAdd new bone:")
        bone_name = input("Bone name: ").strip()
        if not bone_name:
            print("Bone name cannot be empty.")
            return
            
        parent_name = input("Parent bone name: ").strip()
        if not parent_name:
            print("Parent bone name cannot be empty.")
            return
            
        try:
            x = float(input("X position: "))
            y = float(input("Y position: "))
            z = float(input("Z position: "))
            position = (x, y, z)
            
            rx = float(input("X rotation: "))
            ry = float(input("Y rotation: "))
            rz = float(input("Z rotation: "))
            rotation = (rx, ry, rz)
            
            new_bone = BoneInfo(bone_name, parent_name, position, rotation)
            self.current_rig.bones.append(new_bone)
            
            # Add to skeleton if it exists
            if self.current_skeleton:
                self._add_bone_to_skeleton(self.current_skeleton, new_bone)
                
            print(f"Added bone: {bone_name}")
            
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
            
    def _remove_bone_from_rig(self):
        """Remove a bone from the current rig"""
        if not self.current_rig.bones:
            print("No bones in current rig.")
            return
            
        print("\nCurrent bones:")
        for i, bone in enumerate(self.current_rig.bones, 1):
            print(f"{i}. {bone.name}")
            
        try:
            choice = int(input("Select bone to remove (number): ")) - 1
            if 0 <= choice < len(self.current_rig.bones):
                removed_bone = self.current_rig.bones.pop(choice)
                print(f"Removed bone: {removed_bone.name}")
            else:
                print("Invalid selection.")
        except ValueError:
            print("Please enter a valid number.")
            
    def _modify_bone_in_rig(self):
        """Modify a bone in the current rig"""
        if not self.current_rig.bones:
            print("No bones in current rig.")
            return
            
        print("\nCurrent bones:")
        for i, bone in enumerate(self.current_rig.bones, 1):
            print(f"{i}. {bone.name}")
            
        try:
            choice = int(input("Select bone to modify (number): ")) - 1
            if 0 <= choice < len(self.current_rig.bones):
                bone = self.current_rig.bones[choice]
                print(f"\nModifying bone: {bone.name}")
                print("Current position:", bone.position)
                print("Current rotation:", bone.rotation)
                
                # Modify position
                new_x = input(f"New X position (current: {bone.position[0]}): ").strip()
                if new_x:
                    bone.position = (float(new_x), bone.position[1], bone.position[2])
                    
                new_y = input(f"New Y position (current: {bone.position[1]}): ").strip()
                if new_y:
                    bone.position = (bone.position[0], float(new_y), bone.position[2])
                    
                new_z = input(f"New Z position (current: {bone.position[2]}): ").strip()
                if new_z:
                    bone.position = (bone.position[0], bone.position[1], float(new_z))
                    
                print(f"Updated bone: {bone.name} at position {bone.position}")
            else:
                print("Invalid selection.")
        except ValueError:
            print("Please enter a valid number.")
            
    def _add_controls(self):
        """Add control objects to the rig"""
        if not self.current_rig:
            print("No rig loaded. Please create or load a rig first.")
            return
            
        print(f"\nAdding controls to rig: {self.current_rig.name}")
        print("1. Add FK Controls")
        print("2. Add IK Controls")
        print("3. Add Custom Controls")
        print("4. Back to Main Menu")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            self._add_fk_controls()
        elif choice == "2":
            self._add_ik_controls()
        elif choice == "3":
            self._add_custom_controls()
        elif choice == "4":
            return
        else:
            print("Invalid choice.")
            
    def _add_fk_controls(self):
        """Add FK (Forward Kinematics) controls"""
        print("\nAdding FK controls...")
        print("FK controls allow direct manipulation of individual bones.")
        
        # This would create FK control objects in Unreal Engine
        print("FK controls would be created here using Unreal's Control Rig system.")
        
    def _add_ik_controls(self):
        """Add IK (Inverse Kinematics) controls"""
        print("\nAdding IK controls...")
        print("IK controls allow manipulation of end effectors.")
        
        # This would create IK control objects in Unreal Engine
        print("IK controls would be created here using Unreal's Control Rig system.")
        
    def _add_custom_controls(self):
        """Add custom control objects"""
        print("\nAdding custom controls...")
        control_name = input("Control name: ").strip()
        if not control_name:
            print("Control name cannot be empty.")
            return
            
        print("Control types:")
        print("1. Circle")
        print("2. Square")
        print("3. Diamond")
        print("4. Arrow")
        
        try:
            choice = int(input("Select control type (1-4): "))
            control_types = ["circle", "square", "diamond", "arrow"]
            if 1 <= choice <= 4:
                control_type = control_types[choice - 1]
                print(f"Creating {control_type} control: {control_name}")
                # This would create the actual control object
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a valid number.")
            
    def _setup_constraints(self):
        """Setup constraints between bones and controls"""
        if not self.current_rig:
            print("No rig loaded. Please create or load a rig first.")
            return
            
        print(f"\nSetting up constraints for rig: {self.current_rig.name}")
        print("1. Parent Constraint")
        print("2. Orient Constraint")
        print("3. Scale Constraint")
        print("4. IK Constraint")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            self._setup_parent_constraint()
        elif choice == "2":
            self._setup_orient_constraint()
        elif choice == "3":
            self._setup_scale_constraint()
        elif choice == "4":
            self._setup_ik_constraint()
        elif choice == "5":
            return
        else:
            print("Invalid choice.")
            
    def _setup_parent_constraint(self):
        """Setup parent constraints"""
        print("\nSetting up parent constraint...")
        print("Parent constraints maintain position, rotation, and scale relationships.")
        # Implementation would go here
        
    def _setup_orient_constraint(self):
        """Setup orient constraints"""
        print("\nSetting up orient constraint...")
        print("Orient constraints maintain rotation relationships.")
        # Implementation would go here
        
    def _setup_scale_constraint(self):
        print("\nSetting up scale constraint...")
        print("Scale constraints maintain scale relationships.")
        # Implementation would go here
        
    def _setup_ik_constraint(self):
        """Setup IK constraints"""
        print("\nSetting up IK constraint...")
        print("IK constraints create inverse kinematics chains.")
        # Implementation would go here
        
    def _export_rig(self):
        """Export the current rig"""
        if not self.current_rig:
            print("No rig loaded. Please create or load a rig first.")
            return
            
        print(f"\nExporting rig: {self.current_rig.name}")
        print("1. Export as Control Rig")
        print("2. Export as Skeleton")
        print("3. Export as FBX")
        print("4. Back to Main Menu")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            self._export_as_control_rig()
        elif choice == "2":
            self._export_as_skeleton()
        elif choice == "3":
            self._export_as_fbx()
        elif choice == "4":
            return
        else:
            print("Invalid choice.")
            
    def _export_as_control_rig(self):
        """Export the rig as a Control Rig asset"""
        print("\nExporting as Control Rig...")
        # Implementation would create a Control Rig asset in Unreal Engine
        
    def _export_as_skeleton(self):
        """Export the rig as a Skeleton asset"""
        print("\nExporting as Skeleton...")
        # Implementation would save the skeleton asset
        
    def _export_as_fbx(self):
        """Export the rig as FBX file"""
        print("\nExporting as FBX...")
        # Implementation would export to FBX format
        
    def _rig_presets_menu(self):
        """Display rig presets menu"""
        print("\n" + "=" * 40)
        print("RIG PRESETS")
        print("=" * 40)
        
        for i, (key, preset) in enumerate(self.rig_presets.items(), 1):
            print(f"{i}. {preset.name} ({preset.rig_type.value})")
            print(f"   Bones: {len(preset.bones)}")
            print(f"   Controls: {len(preset.controls)}")
            print()
            
        print("Press Enter to return to main menu...")
        input()

def main():
    """Main entry point for the Unreal Synoptic Rigger"""
    print("Initializing Unreal Engine Synoptic Rigger...")
    
    # Check if we're running in Unreal Engine
    try:
        # This would work if running inside Unreal Engine
        unreal.log("Unreal Synoptic Rigger initialized")
    except:
        print("Note: This script is designed to run within Unreal Engine")
        print("Some features may not work outside of the Unreal Engine environment")
    
    # Create and run the rigger
    rigger = UnrealSynopticRigger()
    rigger.create_synoptic_interface()

if __name__ == "__main__":
    main()
