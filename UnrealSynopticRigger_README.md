# Unreal Engine Synoptic Rigger

A comprehensive rigging tool for Unreal Engine inspired by Blur Studio's Synoptic system. This tool provides a user-friendly interface for creating, editing, and managing character rigs directly within Unreal Engine.

## Features

- **Blur Studio-Inspired Interface**: Clean, intuitive UI similar to Blur Studio's Synoptic rigging system
- **Multiple Rig Types**: Support for biped, quadruped, bird, fish, and custom rig types
- **Control Rig Integration**: Full integration with Unreal Engine's Control Rig system
- **Advanced Rigging Tools**: FK/IK controls, constraints, spline chains, and more
- **Preset System**: Pre-built rig presets for common character types
- **Export/Import**: Support for FBX export and custom preset formats
- **Real-time Preview**: 3D viewport for real-time rig preview and editing

## Installation

1. Copy all Python files to your Unreal Engine project's Scripts directory
2. Ensure Python is enabled in your Unreal Engine project
3. Run the main script from the Unreal Engine Python console

## Quick Start

### Basic Usage

```python
# Import the main rigger
from UnrealSynopticRigger import UnrealSynopticRigger

# Create a new rigger instance
rigger = UnrealSynopticRigger()

# Launch the synoptic interface
rigger.create_synoptic_interface()
```

### Creating a Biped Rig

```python
# Create a biped rig from preset
rigger = UnrealSynopticRigger()
rigger._create_from_preset()  # Select biped preset
```

### Custom Rig Creation

```python
# Create a custom rig
rigger = UnrealSynopticRigger()

# Add bones manually
rigger._add_bone_to_rig()
# Follow the prompts to add bones, controls, and constraints
```

## File Structure

```
UnrealSynopticRigger/
├── UnrealSynopticRigger.py          # Main rigging script
├── UnrealSynopticUI.py              # UI module
├── UnrealRiggingUtils.py            # Utility functions
├── UnrealControlRigIntegration.py   # Control Rig integration
└── UnrealSynopticRigger_README.md   # This documentation
```

## Components

### 1. Main Rigger (`UnrealSynopticRigger.py`)

The core rigging system that provides:
- Rig creation and management
- Preset system
- Bone hierarchy management
- Control creation
- Constraint setup

**Key Classes:**
- `UnrealSynopticRigger`: Main rigging class
- `BoneInfo`: Bone data structure
- `RigPreset`: Preset configuration
- `RigType`: Enum for rig types
- `ControlType`: Enum for control types

### 2. UI Module (`UnrealSynopticUI.py`)

Provides the Blur Studio-inspired interface:
- Main window with toolbar
- Left sidebar for rig hierarchy
- Center viewport for 3D preview
- Right panel for properties and controls
- Bottom status bar

**Key Classes:**
- `UnrealSynopticUI`: Main UI manager
- `UIElement`: Base UI element class
- `Button`, `Panel`, `Label`: UI components
- `Slider`, `ListBox`, `TreeView`: Interactive elements
- `UITheme`: Theme management

### 3. Rigging Utils (`UnrealRiggingUtils.py`)

Common rigging operations and helper functions:
- Bone hierarchy creation
- Control shape generation
- IK/FK chain creation
- Constraint management
- Rig validation and optimization

**Key Classes:**
- `UnrealRiggingUtils`: Main utility class
- `Vector3`: 3D vector operations
- `Quaternion`: Rotation handling
- `Transform`: Transform operations
- `BoneType`: Bone type enumeration
- `ControlShape`: Control shape enumeration

### 4. Control Rig Integration (`UnrealControlRigIntegration.py`)

Advanced integration with Unreal Engine's Control Rig system:
- Control Rig creation and management
- Node-based rigging
- IK chain creation
- Constraint chains
- Spline chains

**Key Classes:**
- `UnrealControlRigIntegration`: Main integration class
- `ControlRigNode`: Control Rig node definition
- `ControlRigConnection`: Node connection
- `ControlRigGraph`: Graph structure
- `ControlRigNodeType`: Node type enumeration

## Usage Examples

### Example 1: Creating a Simple Biped Rig

```python
from UnrealSynopticRigger import UnrealSynopticRigger

# Initialize the rigger
rigger = UnrealSynopticRigger()

# Create a biped rig from preset
rigger._create_from_preset()
# Select option 1 (biped preset)
# The rig will be created with standard biped bones and controls
```

### Example 2: Adding Custom Controls

```python
# After creating a rig, add custom controls
rigger._add_controls()
# Select control type (FK, IK, or Custom)
# Follow prompts to configure the control
```

### Example 3: Setting Up IK Chains

```python
from UnrealControlRigIntegration import UnrealControlRigIntegration

# Create Control Rig integration
integration = UnrealControlRigIntegration()

# Create IK chain for arm
integration.create_ik_chain(
    control_rig=your_control_rig,
    start_bone="upperarm_l",
    end_bone="hand_l",
    pole_vector_bone="elbow_l"
)
```

### Example 4: Creating Constraints

```python
# Create parent constraint
integration.create_constraint_chain(
    control_rig=your_control_rig,
    source_bone="spine_03",
    target_bone="head",
    constraint_type="parent"
)
```

### Example 5: Using Rigging Utils

```python
from UnrealRiggingUtils import UnrealRiggingUtils

# Create utils instance
utils = UnrealRiggingUtils()

# Create control shape
circle_control = utils.create_control_shape(
    shape_type=ControlShape.CIRCLE,
    size=1.5,
    color=(1.0, 0.0, 0.0)
)

# Calculate bone length
bone1 = Vector3(0, 0, 0)
bone2 = Vector3(0, 0, 10)
length = utils.calculate_bone_length(bone1, bone2)
print(f"Bone length: {length}")
```

## Rig Presets

### Biped Preset

The biped preset includes:
- Root bone
- Pelvis
- 3 spine bones
- Neck and head
- Left and right arms (clavicle, upperarm, lowerarm, hand)
- Left and right legs (thigh, calf, foot)

### Quadruped Preset

The quadruped preset includes:
- Root bone
- Spine chain
- Head and neck
- Four legs with appropriate bone structure
- Tail bones

### Custom Presets

You can create custom presets by:
1. Using the custom rig creation tool
2. Modifying existing presets
3. Saving your own preset configurations

## Control Types

### FK Controls
- Forward Kinematics controls
- Direct bone manipulation
- Hierarchical bone movement

### IK Controls
- Inverse Kinematics controls
- End effector manipulation
- Automatic bone chain solving

### Spline Controls
- Spline-based bone chains
- Smooth curve deformation
- Flexible spine and tail rigs

### Custom Controls
- User-defined control shapes
- Custom control behaviors
- Specialized rigging solutions

## Constraint Types

### Parent Constraint
- Maintains position, rotation, and scale relationships
- Useful for attaching objects to bones

### Orient Constraint
- Maintains rotation relationships
- Useful for bone orientation

### Scale Constraint
- Maintains scale relationships
- Useful for proportional scaling

### IK Constraint
- Creates inverse kinematics chains
- Automatic bone chain solving

## Advanced Features

### Real-time Preview
The 3D viewport provides real-time preview of your rig:
- Wireframe and shaded display modes
- Perspective and orthographic views
- Grid and gizmo controls
- Interactive bone selection

### Rig Validation
Built-in validation checks for:
- Missing bone references
- Invalid bone hierarchies
- Constraint errors
- Control configuration issues

### Performance Optimization
Automatic optimization features:
- Remove unused bones
- Optimize constraint chains
- Reduce redundant calculations
- Improve execution order

## Troubleshooting

### Common Issues

1. **Skeleton Creation Fails**
   - Ensure you have proper permissions
   - Check that the target directory exists
   - Verify Unreal Engine is properly initialized

2. **Control Rig Integration Issues**
   - Make sure Control Rig plugin is enabled
   - Check that the target skeleton is valid
   - Verify node creation permissions

3. **UI Not Displaying**
   - Ensure you're running within Unreal Engine
   - Check Python console for error messages
   - Verify all dependencies are loaded

### Error Messages

- `"Failed to create skeleton"`: Check file permissions and directory structure
- `"Control Rig creation failed"`: Verify Control Rig plugin is enabled
- `"Invalid bone reference"`: Check bone hierarchy and naming
- `"Constraint setup failed"`: Verify source and target bones exist

## Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments

- Inspired by Blur Studio's Synoptic rigging system
- Built for Unreal Engine's Control Rig system
- Community contributions and feedback

## Support

For support and questions:
- Check the documentation
- Review the troubleshooting section
- Submit issues on the project repository
- Contact the development team

## Changelog

### Version 1.0.0
- Initial release
- Basic rigging functionality
- Blur Studio-inspired UI
- Control Rig integration
- Preset system
- Export/import capabilities

## Future Plans

- Enhanced UI with more Blur Studio features
- Additional rig presets
- Advanced constraint types
- Animation integration
- Performance improvements
- Community feedback integration
