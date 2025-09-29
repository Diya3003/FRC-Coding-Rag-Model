import os
from pathlib import Path

def extract_rst_content(rst_file_path):
    """Extract plain text content from RST file"""
    try:
        with open(rst_file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        lines = content.split('\n')
        clean_lines = []
        
        for line in lines:
            if line.startswith('.. ') or line.startswith(':'):
                continue
            if line and all(c in '=-~^' for c in line.strip()):
                continue
            clean_lines.append(line)
        
        return '\n'.join(clean_lines)
    
    except Exception as e:
        print(f"Error processing {rst_file_path}: {e}")
        return ""

def extract_essential_frc_docs():
    """Extract only the most essential FRC programming and controls docs"""
    base_path = Path("frc-docs-repo/source/docs")
    output_dir = Path("data")
    
    output_dir.mkdir(exist_ok=True)
    
    essential_files = [
        # Command-based programming (5 files)
        ("software/commandbased/what-is-command-based.rst", "commandbased_what-is-command-based.txt"),
        ("software/commandbased/subsystems.rst", "commandbased_subsystems.txt"),
        ("software/commandbased/commands.rst", "commandbased_commands.txt"),
        ("software/commandbased/binding-commands-to-triggers.rst", "commandbased_binding-commands-to-triggers.txt"),
        ("software/commandbased/command-scheduler.rst", "commandbased_command-scheduler.txt"),
        
        # Motor control (3 files)
        ("software/hardware-apis/motors/using-motor-controllers.rst", "motors_using-motor-controllers.txt"),
        ("software/hardware-apis/motors/pwm-controllers.rst", "motors_pwm-controllers.txt"),
        ("software/hardware-apis/motors/wpi-drive-classes.rst", "motors_wpi-drive-classes.txt"),
        
        # Sensors (4 files)
        ("software/hardware-apis/sensors/sensor-overview-software.rst", "sensors_sensor-overview-software.txt"),
        ("software/hardware-apis/sensors/encoders-software.rst", "sensors_encoders-software.txt"),
        ("software/hardware-apis/sensors/gyros-software.rst", "sensors_gyros-software.txt"),
        ("hardware/sensors/sensor-overview-hardware.rst", "sensors_sensor-overview-hardware.txt"),
        
        # CAN and networking (2 files)
        ("software/can-devices/can-addressing.rst", "can_can-addressing.txt"),
        ("software/can-devices/using-can-devices.rst", "can_using-can-devices.txt"),
        
        # Hardware wiring (3 files)
        ("hardware/hardware-basics/can-wiring-basics.rst", "wiring_can-wiring-basics.txt"),
        ("hardware/hardware-basics/wiring-best-practices.rst", "wiring_wiring-best-practices.txt"),
        ("hardware/hardware-basics/robot-battery.rst", "wiring_robot-battery.txt"),
        
        # Controls theory (4 files)
        ("software/advanced-controls/introduction/introduction-to-pid.rst", "controls_introduction-to-pid.txt"),
        ("software/advanced-controls/introduction/control-system-basics.rst", "controls_control-system-basics.txt"),
        ("controls-overviews/control-system-hardware.rst", "controls_control-system-hardware.txt"),
        ("controls-overviews/control-system-software.rst", "controls_control-system-software.txt"),
    ]
    
    extracted_count = 0
    for source_path, output_name in essential_files:
        full_source = base_path / source_path
        if full_source.exists():
            content = extract_rst_content(full_source)
            if content.strip():
                output_path = output_dir / output_name
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Extracted: {output_name}")
                extracted_count += 1
        else:
            print(f"File not found: {source_path}")
    
    print(f"\nExtracted {extracted_count} essential FRC documents")

if __name__ == "__main__":
    extract_essential_frc_docs()