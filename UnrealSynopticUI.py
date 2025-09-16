#!/usr/bin/env python3
"""
Unreal Engine Synoptic Rigger - UI Module
Provides a sophisticated user interface for the rigging tool
Inspired by Blur Studio's Synoptic interface design
"""

import unreal
import json
import os
from typing import Dict, List, Tuple, Optional, Any, Callable
from dataclasses import dataclass
from enum import Enum

class UITheme(Enum):
    """UI Theme options"""
    DARK = "dark"
    LIGHT = "light"
    BLUR_STUDIO = "blur_studio"

@dataclass
class UIElement:
    """Base class for UI elements"""
    name: str
    position: Tuple[int, int]
    size: Tuple[int, int]
    visible: bool = True
    enabled: bool = True

@dataclass
class Button(UIElement):
    """Button UI element"""
    text: str
    callback: Optional[Callable] = None
    color: Tuple[float, float, float] = (0.2, 0.2, 0.2)
    text_color: Tuple[float, float, float] = (1.0, 1.0, 1.0)

@dataclass
class Panel(UIElement):
    """Panel UI element"""
    children: List[UIElement] = None
    background_color: Tuple[float, float, float] = (0.1, 0.1, 0.1)
    border_color: Tuple[float, float, float] = (0.3, 0.3, 0.3)
    
    def __post_init__(self):
        if self.children is None:
            self.children = []

@dataclass
class Label(UIElement):
    """Label UI element"""
    text: str
    font_size: int = 12
    text_color: Tuple[float, float, float] = (1.0, 1.0, 1.0)

@dataclass
class Slider(UIElement):
    """Slider UI element"""
    min_value: float = 0.0
    max_value: float = 1.0
    current_value: float = 0.5
    callback: Optional[Callable] = None
    label: str = ""

@dataclass
class ListBox(UIElement):
    """List box UI element"""
    items: List[str] = None
    selected_index: int = -1
    callback: Optional[Callable] = None
    
    def __post_init__(self):
        if self.items is None:
            self.items = []

@dataclass
class TreeView(UIElement):
    """Tree view UI element for hierarchical data"""
    root_items: List[Dict[str, Any]] = None
    selected_item: Optional[str] = None
    callback: Optional[Callable] = None
    
    def __post_init__(self):
        if self.root_items is None:
            self.root_items = []

class UnrealSynopticUI:
    """
    UI Manager for the Unreal Engine Synoptic Rigger
    Provides a Blur Studio-inspired interface
    """
    
    def __init__(self, theme: UITheme = UITheme.BLUR_STUDIO):
        self.theme = theme
        self.elements: Dict[str, UIElement] = {}
        self.panels: Dict[str, Panel] = {}
        self.current_panel = None
        self.window_width = 1200
        self.window_height = 800
        
        # Initialize UI
        self._setup_theme()
        self._create_main_interface()
        
    def _setup_theme(self):
        """Setup the UI theme colors and styles"""
        if self.theme == UITheme.DARK:
            self.colors = {
                'background': (0.1, 0.1, 0.1),
                'panel': (0.15, 0.15, 0.15),
                'button': (0.2, 0.2, 0.2),
                'button_hover': (0.3, 0.3, 0.3),
                'text': (1.0, 1.0, 1.0),
                'text_secondary': (0.7, 0.7, 0.7),
                'accent': (0.0, 0.5, 1.0),
                'success': (0.0, 0.8, 0.0),
                'warning': (1.0, 0.6, 0.0),
                'error': (1.0, 0.0, 0.0)
            }
        elif self.theme == UITheme.LIGHT:
            self.colors = {
                'background': (0.9, 0.9, 0.9),
                'panel': (0.8, 0.8, 0.8),
                'button': (0.7, 0.7, 0.7),
                'button_hover': (0.6, 0.6, 0.6),
                'text': (0.0, 0.0, 0.0),
                'text_secondary': (0.3, 0.3, 0.3),
                'accent': (0.0, 0.3, 0.8),
                'success': (0.0, 0.6, 0.0),
                'warning': (0.8, 0.4, 0.0),
                'error': (0.8, 0.0, 0.0)
            }
        else:  # BLUR_STUDIO theme
            self.colors = {
                'background': (0.05, 0.05, 0.05),
                'panel': (0.12, 0.12, 0.12),
                'button': (0.18, 0.18, 0.18),
                'button_hover': (0.25, 0.25, 0.25),
                'text': (0.9, 0.9, 0.9),
                'text_secondary': (0.6, 0.6, 0.6),
                'accent': (0.0, 0.7, 1.0),
                'success': (0.0, 0.8, 0.2),
                'warning': (1.0, 0.7, 0.0),
                'error': (1.0, 0.2, 0.2)
            }
    
    def _create_main_interface(self):
        """Create the main interface layout"""
        # Main window
        main_panel = Panel(
            name="main_panel",
            position=(0, 0),
            size=(self.window_width, self.window_height),
            background_color=self.colors['background']
        )
        
        # Top toolbar
        toolbar = self._create_toolbar()
        main_panel.children.append(toolbar)
        
        # Left sidebar - Rig hierarchy
        sidebar = self._create_sidebar()
        main_panel.children.append(sidebar)
        
        # Center area - 3D viewport simulation
        viewport = self._create_viewport()
        main_panel.children.append(viewport)
        
        # Right panel - Properties and controls
        properties_panel = self._create_properties_panel()
        main_panel.children.append(properties_panel)
        
        # Bottom status bar
        status_bar = self._create_status_bar()
        main_panel.children.append(status_bar)
        
        self.panels["main"] = main_panel
        self.current_panel = main_panel
        
    def _create_toolbar(self) -> Panel:
        """Create the top toolbar"""
        toolbar = Panel(
            name="toolbar",
            position=(0, 0),
            size=(self.window_width, 40),
            background_color=self.colors['panel']
        )
        
        # File menu
        file_button = Button(
            name="file_button",
            position=(10, 5),
            size=(60, 30),
            text="File",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        toolbar.children.append(file_button)
        
        # Edit menu
        edit_button = Button(
            name="edit_button",
            position=(80, 5),
            size=(60, 30),
            text="Edit",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        toolbar.children.append(edit_button)
        
        # Tools menu
        tools_button = Button(
            name="tools_button",
            position=(150, 5),
            size=(60, 30),
            text="Tools",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        toolbar.children.append(tools_button)
        
        # View menu
        view_button = Button(
            name="view_button",
            position=(220, 5),
            size=(60, 30),
            text="View",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        toolbar.children.append(view_button)
        
        # Help menu
        help_button = Button(
            name="help_button",
            position=(290, 5),
            size=(60, 30),
            text="Help",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        toolbar.children.append(help_button)
        
        # Separator
        separator = Label(
            name="separator",
            position=(370, 5),
            size=(2, 30),
            text="|",
            text_color=self.colors['text_secondary']
        )
        toolbar.children.append(separator)
        
        # Quick action buttons
        new_rig_button = Button(
            name="new_rig_button",
            position=(390, 5),
            size=(80, 30),
            text="New Rig",
            color=self.colors['accent'],
            text_color=self.colors['text']
        )
        toolbar.children.append(new_rig_button)
        
        load_rig_button = Button(
            name="load_rig_button",
            position=(480, 5),
            size=(80, 30),
            text="Load Rig",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        toolbar.children.append(load_rig_button)
        
        save_rig_button = Button(
            name="save_rig_button",
            position=(570, 5),
            size=(80, 30),
            text="Save Rig",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        toolbar.children.append(save_rig_button)
        
        return toolbar
        
    def _create_sidebar(self) -> Panel:
        """Create the left sidebar with rig hierarchy"""
        sidebar = Panel(
            name="sidebar",
            position=(0, 40),
            size=(250, self.window_height - 80),
            background_color=self.colors['panel']
        )
        
        # Sidebar header
        header = Label(
            name="sidebar_header",
            position=(10, 10),
            size=(230, 25),
            text="Rig Hierarchy",
            font_size=14,
            text_color=self.colors['text']
        )
        sidebar.children.append(header)
        
        # Tree view for rig hierarchy
        tree_view = TreeView(
            name="rig_hierarchy",
            position=(10, 40),
            size=(230, 300),
            root_items=[
                {
                    "name": "Root",
                    "type": "root",
                    "children": [
                        {
                            "name": "Pelvis",
                            "type": "pelvis",
                            "children": [
                                {"name": "Spine_01", "type": "spine", "children": []},
                                {"name": "Spine_02", "type": "spine", "children": []},
                                {"name": "Spine_03", "type": "spine", "children": []}
                            ]
                        },
                        {
                            "name": "Left_Leg",
                            "type": "leg",
                            "children": [
                                {"name": "Thigh_L", "type": "thigh", "children": []},
                                {"name": "Calf_L", "type": "calf", "children": []},
                                {"name": "Foot_L", "type": "foot", "children": []}
                            ]
                        },
                        {
                            "name": "Right_Leg",
                            "type": "leg",
                            "children": [
                                {"name": "Thigh_R", "type": "thigh", "children": []},
                                {"name": "Calf_R", "type": "calf", "children": []},
                                {"name": "Foot_R", "type": "foot", "children": []}
                            ]
                        }
                    ]
                }
            ]
        )
        sidebar.children.append(tree_view)
        
        # Bone properties section
        bone_props_header = Label(
            name="bone_props_header",
            position=(10, 350),
            size=(230, 25),
            text="Bone Properties",
            font_size=14,
            text_color=self.colors['text']
        )
        sidebar.children.append(bone_props_header)
        
        # Bone name
        bone_name_label = Label(
            name="bone_name_label",
            position=(10, 380),
            size=(100, 20),
            text="Name:",
            text_color=self.colors['text_secondary']
        )
        sidebar.children.append(bone_name_label)
        
        bone_name_value = Label(
            name="bone_name_value",
            position=(120, 380),
            size=(120, 20),
            text="None Selected",
            text_color=self.colors['text']
        )
        sidebar.children.append(bone_name_value)
        
        # Bone position
        pos_label = Label(
            name="pos_label",
            position=(10, 410),
            size=(100, 20),
            text="Position:",
            text_color=self.colors['text_secondary']
        )
        sidebar.children.append(pos_label)
        
        pos_x_label = Label(
            name="pos_x_label",
            position=(10, 430),
            size=(20, 20),
            text="X:",
            text_color=self.colors['text_secondary']
        )
        sidebar.children.append(pos_x_label)
        
        pos_x_value = Label(
            name="pos_x_value",
            position=(35, 430),
            size=(60, 20),
            text="0.000",
            text_color=self.colors['text']
        )
        sidebar.children.append(pos_x_value)
        
        pos_y_label = Label(
            name="pos_y_label",
            position=(100, 430),
            size=(20, 20),
            text="Y:",
            text_color=self.colors['text_secondary']
        )
        sidebar.children.append(pos_y_label)
        
        pos_y_value = Label(
            name="pos_y_value",
            position=(125, 430),
            size=(60, 20),
            text="0.000",
            text_color=self.colors['text']
        )
        sidebar.children.append(pos_y_value)
        
        pos_z_label = Label(
            name="pos_z_label",
            position=(190, 430),
            size=(20, 20),
            text="Z:",
            text_color=self.colors['text_secondary']
        )
        sidebar.children.append(pos_z_label)
        
        pos_z_value = Label(
            name="pos_z_value",
            position=(215, 430),
            size=(60, 20),
            text="0.000",
            text_color=self.colors['text']
        )
        sidebar.children.append(pos_z_value)
        
        return sidebar
        
    def _create_viewport(self) -> Panel:
        """Create the center viewport area"""
        viewport = Panel(
            name="viewport",
            position=(250, 40),
            size=(700, self.window_height - 80),
            background_color=(0.05, 0.05, 0.05)
        )
        
        # Viewport header
        viewport_header = Label(
            name="viewport_header",
            position=(10, 10),
            size=(680, 25),
            text="3D Viewport - Rig Preview",
            font_size=14,
            text_color=self.colors['text']
        )
        viewport.children.append(viewport_header)
        
        # Viewport controls
        view_controls = Panel(
            name="view_controls",
            position=(10, 40),
            size=(680, 30),
            background_color=self.colors['panel']
        )
        
        # View mode buttons
        perspective_button = Button(
            name="perspective_button",
            position=(10, 5),
            size=(80, 20),
            text="Perspective",
            color=self.colors['accent'],
            text_color=self.colors['text']
        )
        view_controls.children.append(perspective_button)
        
        ortho_button = Button(
            name="ortho_button",
            position=(100, 5),
            size=(80, 20),
            text="Orthographic",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        view_controls.children.append(ortho_button)
        
        # Display options
        wireframe_button = Button(
            name="wireframe_button",
            position=(200, 5),
            size=(80, 20),
            text="Wireframe",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        view_controls.children.append(wireframe_button)
        
        shaded_button = Button(
            name="shaded_button",
            position=(290, 5),
            size=(80, 20),
            text="Shaded",
            color=self.colors['accent'],
            text_color=self.colors['text']
        )
        view_controls.children.append(shaded_button)
        
        # Grid toggle
        grid_button = Button(
            name="grid_button",
            position=(380, 5),
            size=(60, 20),
            text="Grid",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        view_controls.children.append(grid_button)
        
        # Gizmo controls
        gizmo_label = Label(
            name="gizmo_label",
            position=(450, 5),
            size=(40, 20),
            text="Gizmo:",
            text_color=self.colors['text_secondary']
        )
        view_controls.children.append(gizmo_label)
        
        gizmo_button = Button(
            name="gizmo_button",
            position=(500, 5),
            size=(60, 20),
            text="World",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        view_controls.children.append(gizmo_button)
        
        viewport.children.append(view_controls)
        
        # 3D viewport area (simulated)
        viewport_area = Panel(
            name="viewport_area",
            position=(10, 80),
            size=(680, 500),
            background_color=(0.02, 0.02, 0.02),
            border_color=self.colors['accent']
        )
        
        # Viewport content simulation
        viewport_content = Label(
            name="viewport_content",
            position=(340, 250),
            size=(200, 50),
            text="3D Viewport\n(Rig Preview)",
            font_size=16,
            text_color=self.colors['text_secondary']
        )
        viewport_area.children.append(viewport_content)
        
        viewport.children.append(viewport_area)
        
        return viewport
        
    def _create_properties_panel(self) -> Panel:
        """Create the right properties panel"""
        properties_panel = Panel(
            name="properties_panel",
            position=(950, 40),
            size=(250, self.window_height - 80),
            background_color=self.colors['panel']
        )
        
        # Properties header
        props_header = Label(
            name="props_header",
            position=(10, 10),
            size=(230, 25),
            text="Properties & Controls",
            font_size=14,
            text_color=self.colors['text']
        )
        properties_panel.children.append(props_header)
        
        # Control creation section
        control_header = Label(
            name="control_header",
            position=(10, 40),
            size=(230, 25),
            text="Add Controls",
            font_size=12,
            text_color=self.colors['text']
        )
        properties_panel.children.append(control_header)
        
        # Control type selection
        control_type_label = Label(
            name="control_type_label",
            position=(10, 70),
            size=(100, 20),
            text="Control Type:",
            text_color=self.colors['text_secondary']
        )
        properties_panel.children.append(control_type_label)
        
        control_type_list = ListBox(
            name="control_type_list",
            position=(10, 90),
            size=(230, 100),
            items=["FK Control", "IK Control", "Spline Control", "Custom Control"]
        )
        properties_panel.children.append(control_type_list)
        
        # Control properties
        control_props_header = Label(
            name="control_props_header",
            position=(10, 200),
            size=(230, 25),
            text="Control Properties",
            font_size=12,
            text_color=self.colors['text']
        )
        properties_panel.children.append(control_props_header)
        
        # Control size
        size_label = Label(
            name="size_label",
            position=(10, 230),
            size=(80, 20),
            text="Size:",
            text_color=self.colors['text_secondary']
        )
        properties_panel.children.append(size_label)
        
        size_slider = Slider(
            name="size_slider",
            position=(10, 250),
            size=(230, 20),
            min_value=0.1,
            max_value=5.0,
            current_value=1.0,
            label="Control Size"
        )
        properties_panel.children.append(size_slider)
        
        # Control color
        color_label = Label(
            name="color_label",
            position=(10, 280),
            size=(80, 20),
            text="Color:",
            text_color=self.colors['text_secondary']
        )
        properties_panel.children.append(color_label)
        
        color_buttons = Panel(
            name="color_buttons",
            position=(10, 300),
            size=(230, 40),
            background_color=self.colors['background']
        )
        
        # Color picker buttons
        colors = [
            ((1.0, 0.0, 0.0), "Red"),
            ((0.0, 1.0, 0.0), "Green"),
            ((0.0, 0.0, 1.0), "Blue"),
            ((1.0, 1.0, 0.0), "Yellow"),
            ((1.0, 0.0, 1.0), "Magenta"),
            ((0.0, 1.0, 1.0), "Cyan")
        ]
        
        for i, (color, name) in enumerate(colors):
            x = 10 + (i % 3) * 70
            y = 5 + (i // 3) * 15
            color_button = Button(
                name=f"color_button_{i}",
                position=(x, y),
                size=(60, 12),
                text=name,
                color=color,
                text_color=(1.0, 1.0, 1.0)
            )
            color_buttons.children.append(color_button)
            
        properties_panel.children.append(color_buttons)
        
        # Add control button
        add_control_button = Button(
            name="add_control_button",
            position=(10, 350),
            size=(230, 30),
            text="Add Control",
            color=self.colors['accent'],
            text_color=self.colors['text']
        )
        properties_panel.children.append(add_control_button)
        
        # Constraints section
        constraints_header = Label(
            name="constraints_header",
            position=(10, 390),
            size=(230, 25),
            text="Constraints",
            font_size=12,
            text_color=self.colors['text']
        )
        properties_panel.children.append(constraints_header)
        
        # Constraint buttons
        parent_constraint_button = Button(
            name="parent_constraint_button",
            position=(10, 420),
            size=(110, 25),
            text="Parent",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        properties_panel.children.append(parent_constraint_button)
        
        orient_constraint_button = Button(
            name="orient_constraint_button",
            position=(130, 420),
            size=(110, 25),
            text="Orient",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        properties_panel.children.append(orient_constraint_button)
        
        ik_constraint_button = Button(
            name="ik_constraint_button",
            position=(10, 450),
            size=(110, 25),
            text="IK",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        properties_panel.children.append(ik_constraint_button)
        
        scale_constraint_button = Button(
            name="scale_constraint_button",
            position=(130, 450),
            size=(110, 25),
            text="Scale",
            color=self.colors['button'],
            text_color=self.colors['text']
        )
        properties_panel.children.append(scale_constraint_button)
        
        return properties_panel
        
    def _create_status_bar(self) -> Panel:
        """Create the bottom status bar"""
        status_bar = Panel(
            name="status_bar",
            position=(0, self.window_height - 40),
            size=(self.window_width, 40),
            background_color=self.colors['panel']
        )
        
        # Status message
        status_message = Label(
            name="status_message",
            position=(10, 10),
            size=(400, 20),
            text="Ready - Unreal Synoptic Rigger",
            text_color=self.colors['text']
        )
        status_bar.children.append(status_message)
        
        # Progress bar
        progress_label = Label(
            name="progress_label",
            position=(420, 10),
            size=(100, 20),
            text="Progress:",
            text_color=self.colors['text_secondary']
        )
        status_bar.children.append(progress_label)
        
        progress_bar = Slider(
            name="progress_bar",
            position=(530, 10),
            size=(200, 20),
            min_value=0.0,
            max_value=100.0,
            current_value=0.0
        )
        status_bar.children.append(progress_bar)
        
        # Version info
        version_info = Label(
            name="version_info",
            position=(self.window_width - 150, 10),
            size=(140, 20),
            text="v1.0.0",
            text_color=self.colors['text_secondary']
        )
        status_bar.children.append(version_info)
        
        return status_bar
        
    def render_ui(self):
        """Render the UI (simulated for console output)"""
        print("\n" + "=" * self.window_width)
        print("UNREAL ENGINE SYNOPTIC RIGGER - UI INTERFACE")
        print("=" * self.window_width)
        
        # Render main panel
        if self.current_panel:
            self._render_panel(self.current_panel, 0)
            
    def _render_panel(self, panel: Panel, indent: int = 0):
        """Render a panel and its children"""
        indent_str = "  " * indent
        
        print(f"{indent_str}Panel: {panel.name} ({panel.size[0]}x{panel.size[1]})")
        
        for child in panel.children:
            if isinstance(child, Panel):
                self._render_panel(child, indent + 1)
            elif isinstance(child, Button):
                print(f"{indent_str}  Button: {child.text} ({child.size[0]}x{child.size[1]})")
            elif isinstance(child, Label):
                print(f"{indent_str}  Label: {child.text}")
            elif isinstance(child, Slider):
                print(f"{indent_str}  Slider: {child.label} ({child.current_value:.2f})")
            elif isinstance(child, ListBox):
                print(f"{indent_str}  ListBox: {len(child.items)} items")
            elif isinstance(child, TreeView):
                print(f"{indent_str}  TreeView: {len(child.root_items)} root items")
                
    def get_element(self, name: str) -> Optional[UIElement]:
        """Get a UI element by name"""
        return self.elements.get(name)
        
    def update_element(self, name: str, **kwargs):
        """Update a UI element's properties"""
        element = self.elements.get(name)
        if element:
            for key, value in kwargs.items():
                if hasattr(element, key):
                    setattr(element, key, value)
                    
    def add_callback(self, element_name: str, callback: Callable):
        """Add a callback function to a UI element"""
        element = self.elements.get(element_name)
        if element and hasattr(element, 'callback'):
            element.callback = callback
            
    def show_message(self, message: str, message_type: str = "info"):
        """Show a message in the status bar"""
        color = self.colors.get(message_type, self.colors['text'])
        self.update_element("status_message", text=message, text_color=color)
        
    def set_progress(self, value: float):
        """Set the progress bar value"""
        self.update_element("progress_bar", current_value=value)
        
    def export_ui_config(self, filepath: str):
        """Export UI configuration to file"""
        config = {
            'theme': self.theme.value,
            'window_size': (self.window_width, self.window_height),
            'panels': {}
        }
        
        for name, panel in self.panels.items():
            config['panels'][name] = self._panel_to_dict(panel)
            
        with open(filepath, 'w') as f:
            json.dump(config, f, indent=2)
            
    def _panel_to_dict(self, panel: Panel) -> Dict[str, Any]:
        """Convert a panel to dictionary for serialization"""
        return {
            'name': panel.name,
            'position': panel.position,
            'size': panel.size,
            'visible': panel.visible,
            'enabled': panel.enabled,
            'background_color': panel.background_color,
            'border_color': panel.border_color,
            'children': [self._element_to_dict(child) for child in panel.children]
        }
        
    def _element_to_dict(self, element: UIElement) -> Dict[str, Any]:
        """Convert a UI element to dictionary for serialization"""
        result = {
            'type': element.__class__.__name__,
            'name': element.name,
            'position': element.position,
            'size': element.size,
            'visible': element.visible,
            'enabled': element.enabled
        }
        
        if isinstance(element, Button):
            result.update({
                'text': element.text,
                'color': element.color,
                'text_color': element.text_color
            })
        elif isinstance(element, Label):
            result.update({
                'text': element.text,
                'font_size': element.font_size,
                'text_color': element.text_color
            })
        elif isinstance(element, Slider):
            result.update({
                'min_value': element.min_value,
                'max_value': element.max_value,
                'current_value': element.current_value,
                'label': element.label
            })
        elif isinstance(element, ListBox):
            result.update({
                'items': element.items,
                'selected_index': element.selected_index
            })
        elif isinstance(element, TreeView):
            result.update({
                'root_items': element.root_items,
                'selected_item': element.selected_item
            })
            
        return result

def main():
    """Main entry point for the UI module"""
    print("Initializing Unreal Synoptic Rigger UI...")
    
    # Create UI with Blur Studio theme
    ui = UnrealSynopticUI(theme=UITheme.BLUR_STUDIO)
    
    # Render the interface
    ui.render_ui()
    
    # Export UI configuration
    ui.export_ui_config("/Users/markg/Documents/synoptic_ui_config.json")
    print("\nUI configuration exported to: synoptic_ui_config.json")

if __name__ == "__main__":
    main()
