#!/usr/bin/env python3
"""
Unreal Engine Synoptic Rigger - Usage Examples
Demonstrates how to use the rigging system for various scenarios
"""

import unreal
import os
import sys
from typing import Dict, List, Tuple, Optional, Any

# Import the rigging modules
from UnrealSynopticRigger import UnrealSynopticRigger, BoneInfo, RigType, ControlType
from UnrealSynopticUI import UnrealSynopticUI, UITheme
from UnrealRiggingUtils import UnrealRiggingUtils, Vector3, Quaternion, Transform, ControlShape
from UnrealControlRigIntegration import UnrealControlRigIntegration, ControlRigNodeType

class SynopticRiggerExamples:
    """
    Examples demonstrating the Unreal Synoptic Rigger functionality
    """
    
    def __init__(self):
        self.rigger = UnrealSynopticRigger()
        self.ui = UnrealSynopticUI(theme=UITheme.BLUR_STUDIO)
        self.utils = UnrealRiggingUtils()
        self.control_rig_integration = UnrealControlRigIntegration()
        
    def example_1_basic_biped_rig(self):
        """Example 1: Create a basic biped rig from preset"""
        print("=" * 60)
        print("EXAMPLE 1: Basic Biped Rig Creation")
        print("=" * 60)
        
        # Create a biped rig from preset
        print("Creating biped rig from preset...")
        
        # Get the biped preset
        biped_preset = self.rigger.rig_presets.get("biped")
        if biped_preset:
            print(f"Using preset: {biped_preset.name}")
            print(f"Bones: {len(biped_preset.bones)}")
            print(f"Controls: {len(biped_preset.controls)}")
            
            # Build the rig
            self.rigger._build_rig_from_preset(biped_preset)
            
            print("Biped rig created successfully!")
        else:
            print("Biped preset not found!")
            
    def example_2_custom_rig_creation(self):
        """Example 2: Create a custom rig from scratch"""
        print("\n" + "=" * 60)
        print("EXAMPLE 2: Custom Rig Creation")
        print("=" * 60)
        
        # Create custom bones
        custom_bones = [
            BoneInfo("root", None, (0, 0, 0), (0, 0, 0), bone_type="root"),
            BoneInfo("body", "root", (0, 0, 0), (0, 0, 0), bone_type="body"),
            BoneInfo("head", "body", (0, 0, 5), (0, 0, 0), bone_type="head"),
            BoneInfo("left_arm", "body", (-2, 0, 3), (0, 0, 0), bone_type="arm"),
            BoneInfo("right_arm", "body", (2, 0, 3), (0, 0, 0), bone_type="arm"),
            BoneInfo("left_leg", "body", (-1, 0, -3), (0, 0, 0), bone_type="leg"),
            BoneInfo("right_leg", "body", (1, 0, -3), (0, 0, 0), bone_type="leg"),
        ]
        
        print("Custom bones created:")
        for bone in custom_bones:
            print(f"  - {bone.name} (parent: {bone.parent})")
            
        # Create custom preset
        custom_preset = self.rigger.create_rig_preset(
            name="Custom Character",
            rig_type="custom",
            bones=[{
                'name': bone.name,
                'parent': bone.parent,
                'position': bone.position,
                'rotation': bone.rotation,
                'type': bone.bone_type
            } for bone in custom_bones],
            controls=[],
            constraints=[]
        )
        
        print(f"\nCustom preset created: {custom_preset['name']}")
        
    def example_3_control_creation(self):
        """Example 3: Create various types of controls"""
        print("\n" + "=" * 60)
        print("EXAMPLE 3: Control Creation")
        print("=" * 60)
        
        # Create different control shapes
        control_shapes = [
            (ControlShape.CIRCLE, "Circle Control", (1.0, 0.0, 0.0)),
            (ControlShape.SQUARE, "Square Control", (0.0, 1.0, 0.0)),
            (ControlShape.DIAMOND, "Diamond Control", (0.0, 0.0, 1.0)),
            (ControlShape.ARROW, "Arrow Control", (1.0, 1.0, 0.0)),
            (ControlShape.SPHERE, "Sphere Control", (1.0, 0.0, 1.0)),
        ]
        
        print("Creating control shapes:")
        for shape_type, name, color in control_shapes:
            control_data = self.utils.create_control_shape(
                shape_type=shape_type,
                size=1.0,
                color=color
            )
            print(f"  - {name}: {control_data['type']} (color: {color})")
            
    def example_4_ik_chain_creation(self):
        """Example 4: Create IK chains"""
        print("\n" + "=" * 60)
        print("EXAMPLE 4: IK Chain Creation")
        print("=" * 60)
        
        # Create IK chain for arm
        arm_ik_chain = self.utils.create_ik_chain(
            start_bone="upperarm_l",
            end_bone="hand_l",
            pole_vector_bone="elbow_l"
        )
        
        print("Arm IK chain created:")
        print(f"  - Start bone: {arm_ik_chain['start_bone']}")
        print(f"  - End bone: {arm_ik_chain['end_bone']}")
        print(f"  - Pole vector: {arm_ik_chain['pole_vector_bone']}")
        print(f"  - Stretch enabled: {arm_ik_chain['stretch']}")
        
        # Create IK chain for leg
        leg_ik_chain = self.utils.create_ik_chain(
            start_bone="thigh_l",
            end_bone="foot_l"
        )
        
        print("\nLeg IK chain created:")
        print(f"  - Start bone: {leg_ik_chain['start_bone']}")
        print(f"  - End bone: {leg_ik_chain['end_bone']}")
        
    def example_5_constraint_creation(self):
        """Example 5: Create various constraints"""
        print("\n" + "=" * 60)
        print("EXAMPLE 5: Constraint Creation")
        print("=" * 60)
        
        # Create parent constraint
        parent_constraint = self.utils.create_constraint(
            constraint_type="parent",
            source_bone="spine_03",
            target_bone="head",
            maintain_offset=True,
            translate=True,
            rotate=True,
            scale=False
        )
        
        print("Parent constraint created:")
        print(f"  - Type: {parent_constraint['type']}")
        print(f"  - Source: {parent_constraint['source_bone']}")
        print(f"  - Target: {parent_constraint['target_bone']}")
        print(f"  - Weight: {parent_constraint['weight']}")
        
        # Create orient constraint
        orient_constraint = self.utils.create_constraint(
            constraint_type="orient",
            source_bone="upperarm_l",
            target_bone="lowerarm_l",
            maintain_offset=True
        )
        
        print("\nOrient constraint created:")
        print(f"  - Type: {orient_constraint['type']}")
        print(f"  - Source: {orient_constraint['source_bone']}")
        print(f"  - Target: {orient_constraint['target_bone']}")
        
        # Create IK constraint
        ik_constraint = self.utils.create_constraint(
            constraint_type="ik",
            source_bone="upperarm_l",
            target_bone="hand_l",
            pole_vector="elbow_l",
            stretch=True,
            squash=True
        )
        
        print("\nIK constraint created:")
        print(f"  - Type: {ik_constraint['type']}")
        print(f"  - Source: {ik_constraint['source_bone']}")
        print(f"  - Target: {ik_constraint['target_bone']}")
        
    def example_6_rig_validation(self):
        """Example 6: Validate rig data"""
        print("\n" + "=" * 60)
        print("EXAMPLE 6: Rig Validation")
        print("=" * 60)
        
        # Create test rig data
        test_rig_data = {
            'name': 'Test Rig',
            'rig_type': 'biped',
            'bones': [
                {
                    'name': 'root',
                    'parent': None,
                    'position': [0, 0, 0],
                    'type': 'root'
                },
                {
                    'name': 'pelvis',
                    'parent': 'root',
                    'position': [0, 0, 0],
                    'type': 'pelvis'
                }
            ],
            'controls': [
                {
                    'name': 'root_control',
                    'type': 'root',
                    'bone_name': 'root'
                }
            ],
            'constraints': []
        }
        
        # Validate the rig data
        is_valid, errors = self.utils.validate_rig_data(test_rig_data)
        
        print(f"Rig validation result: {'PASSED' if is_valid else 'FAILED'}")
        if errors:
            print("Errors found:")
            for error in errors:
                print(f"  - {error}")
        else:
            print("No errors found!")
            
    def example_7_rig_optimization(self):
        """Example 7: Optimize rig data"""
        print("\n" + "=" * 60)
        print("EXAMPLE 7: Rig Optimization")
        print("=" * 60)
        
        # Create rig data with some redundancy
        rig_data = {
            'name': 'Optimization Test Rig',
            'rig_type': 'biped',
            'bones': [
                {'name': 'root', 'parent': None, 'position': [0, 0, 0], 'type': 'root'},
                {'name': 'pelvis', 'parent': 'root', 'position': [0, 0, 0], 'type': 'pelvis'},
                {'name': 'unused_bone', 'parent': 'root', 'position': [0, 0, 0], 'type': 'custom'},
            ],
            'controls': [
                {'name': 'root_control', 'type': 'root', 'bone_name': 'root'},
                {'name': 'pelvis_control', 'type': 'pelvis', 'bone_name': 'pelvis'},
            ],
            'constraints': [
                {'type': 'parent', 'source_bone': 'root', 'target_bone': 'pelvis'},
                {'type': 'parent', 'source_bone': 'root', 'target_bone': 'pelvis'},  # Duplicate
            ]
        }
        
        print("Original rig data:")
        print(f"  - Bones: {len(rig_data['bones'])}")
        print(f"  - Controls: {len(rig_data['controls'])}")
        print(f"  - Constraints: {len(rig_data['constraints'])}")
        
        # Optimize the rig
        optimized_rig = self.utils.optimize_rig(rig_data)
        
        print("\nOptimized rig data:")
        print(f"  - Bones: {len(optimized_rig['bones'])}")
        print(f"  - Controls: {len(optimized_rig['controls'])}")
        print(f"  - Constraints: {len(optimized_rig['constraints'])}")
        
        print("Optimization completed!")
        
    def example_8_rig_documentation(self):
        """Example 8: Generate rig documentation"""
        print("\n" + "=" * 60)
        print("EXAMPLE 8: Rig Documentation Generation")
        print("=" * 60)
        
        # Create a sample rig for documentation
        sample_rig = {
            'name': 'Sample Character Rig',
            'rig_type': 'biped',
            'version': '1.0.0',
            'created_date': '2024-01-01',
            'bones': [
                {
                    'name': 'root',
                    'parent': None,
                    'position': [0, 0, 0],
                    'type': 'root'
                },
                {
                    'name': 'pelvis',
                    'parent': 'root',
                    'position': [0, 0, 0],
                    'type': 'pelvis'
                },
                {
                    'name': 'spine_01',
                    'parent': 'pelvis',
                    'position': [0, 0, 10],
                    'type': 'spine'
                }
            ],
            'controls': [
                {
                    'name': 'root_control',
                    'type': 'root',
                    'bone_name': 'root',
                    'shape': 'circle'
                },
                {
                    'name': 'pelvis_control',
                    'type': 'pelvis',
                    'bone_name': 'pelvis',
                    'shape': 'diamond'
                }
            ],
            'constraints': [
                {
                    'type': 'parent',
                    'source_bone': 'root',
                    'target_bone': 'pelvis'
                }
            ]
        }
        
        # Generate documentation
        documentation = self.utils.generate_rig_documentation(sample_rig)
        
        print("Generated documentation:")
        print(documentation)
        
        # Save documentation to file
        doc_file = "/Users/markg/Documents/sample_rig_documentation.md"
        with open(doc_file, 'w') as f:
            f.write(documentation)
        print(f"\nDocumentation saved to: {doc_file}")
        
    def example_9_ui_interface(self):
        """Example 9: Demonstrate UI interface"""
        print("\n" + "=" * 60)
        print("EXAMPLE 9: UI Interface Demonstration")
        print("=" * 60)
        
        # Create UI with different themes
        themes = [UITheme.DARK, UITheme.LIGHT, UITheme.BLUR_STUDIO]
        
        for theme in themes:
            print(f"\nCreating UI with {theme.value} theme...")
            ui = UnrealSynopticUI(theme=theme)
            
            # Show UI structure
            print(f"UI created with {len(ui.panels)} panels")
            print(f"Window size: {ui.window_width}x{ui.window_height}")
            
            # Export UI configuration
            config_file = f"/Users/markg/Documents/ui_config_{theme.value}.json"
            ui.export_ui_config(config_file)
            print(f"UI configuration exported to: {config_file}")
            
    def example_10_control_rig_integration(self):
        """Example 10: Control Rig integration"""
        print("\n" + "=" * 60)
        print("EXAMPLE 10: Control Rig Integration")
        print("=" * 60)
        
        # Create Control Rig nodes
        print("Creating Control Rig nodes...")
        
        # Bone node
        bone_node = ControlRigNode(
            name="Root_Bone",
            node_type=ControlRigNodeType.BONE,
            position=(100, 100),
            properties={
                'bone_name': 'root',
                'transform': {
                    'translation': [0, 0, 0],
                    'rotation': [0, 0, 0],
                    'scale': [1, 1, 1]
                }
            }
        )
        
        # Control node
        control_node = ControlRigNode(
            name="Root_Control",
            node_type=ControlRigNodeType.CONTROL,
            position=(200, 100),
            properties={
                'control_name': 'Root_Control',
                'control_type': 'root',
                'shape': 'circle',
                'size': 2.0,
                'color': [1.0, 1.0, 0.0]
            }
        )
        
        # IK node
        ik_node = ControlRigNode(
            name="Arm_IK",
            node_type=ControlRigNodeType.IK,
            position=(300, 100),
            properties={
                'start_bone': 'upperarm_l',
                'end_bone': 'hand_l',
                'pole_vector': 'elbow_l',
                'stretch': True
            }
        )
        
        print("Control Rig nodes created:")
        print(f"  - {bone_node.name} ({bone_node.node_type.value})")
        print(f"  - {control_node.name} ({control_node.node_type.value})")
        print(f"  - {ik_node.name} ({ik_node.node_type.value})")
        
        # Create Control Rig graph
        graph = ControlRigGraph(
            name="Sample_Rig_Graph",
            nodes=[bone_node, control_node, ik_node],
            connections=[],
            execution_order=[bone_node.name, control_node.name, ik_node.name]
        )
        
        print(f"\nControl Rig graph created: {graph.name}")
        print(f"  - Nodes: {len(graph.nodes)}")
        print(f"  - Connections: {len(graph.connections)}")
        print(f"  - Execution order: {graph.execution_order}")
        
    def run_all_examples(self):
        """Run all examples"""
        print("UNREAL ENGINE SYNOPTIC RIGGER - EXAMPLES")
        print("=" * 80)
        
        examples = [
            self.example_1_basic_biped_rig,
            self.example_2_custom_rig_creation,
            self.example_3_control_creation,
            self.example_4_ik_chain_creation,
            self.example_5_constraint_creation,
            self.example_6_rig_validation,
            self.example_7_rig_optimization,
            self.example_8_rig_documentation,
            self.example_9_ui_interface,
            self.example_10_control_rig_integration
        ]
        
        for i, example_func in enumerate(examples, 1):
            try:
                example_func()
            except Exception as e:
                print(f"\nError in example {i}: {str(e)}")
                
        print("\n" + "=" * 80)
        print("ALL EXAMPLES COMPLETED!")
        print("=" * 80)

def main():
    """Main entry point for examples"""
    print("Unreal Engine Synoptic Rigger - Examples")
    print("=" * 50)
    
    # Create examples instance
    examples = SynopticRiggerExamples()
    
    # Run all examples
    examples.run_all_examples()
    
    print("\nTo run individual examples, call:")
    print("  examples.example_1_basic_biped_rig()")
    print("  examples.example_2_custom_rig_creation()")
    print("  examples.example_3_control_creation()")
    print("  # ... and so on")

if __name__ == "__main__":
    main()
