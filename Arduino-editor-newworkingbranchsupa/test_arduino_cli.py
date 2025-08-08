import subprocess
import json
import os

def run_arduino_cli(command):
    try:
        # Set the path to arduino-cli.exe
        bin_path = 'd:\\Arduino-editor-2\\bin'
        env = os.environ.copy()
        env['PATH'] = f"{bin_path};{env.get('PATH', '')}"
        
        # Use arduino-cli.exe on Windows
        if command[0] == 'arduino-cli':
            command[0] = 'arduino-cli.exe'
        
        # Execute the command with full path
        command[0] = os.path.join(bin_path, command[0])
        print(f"Running command: {' '.join(command)}")
        
        # Run with binary output to avoid encoding issues
        result = subprocess.run(
            command,
            capture_output=True,
            text=False,  # Changed to binary mode
            env=env
        )
        
        print(f"Return code: {result.returncode}")
        print(f"Stderr: {result.stderr.decode('utf-8', errors='replace')}")
        
        if result.returncode == 0:
            try:
                # Try to parse the JSON output with proper encoding handling
                stdout_str = result.stdout.decode('utf-8', errors='replace')
                json_output = json.loads(stdout_str)
                print("JSON parsing successful")
                return json_output
            except json.JSONDecodeError as e:
                print(f"JSON parsing error: {e}")
                print(f"Output: {stdout_str[:500]}...")
                return None
        else:
            print(f"Command failed: {result.stderr.decode('utf-8', errors='replace')}")
            return None
    except Exception as e:
        print(f"Error: {str(e)}")
        return None

# Test the library search function
print("Testing library search...")
result = run_arduino_cli(['arduino-cli', 'lib', 'search', 'arduino', '--format', 'json'])

if result:
    # Check if the expected keys are in the result
    if 'libraries' in result:
        print(f"Found {len(result['libraries'])} libraries")
    else:
        print(f"'libraries' key not found in result. Keys: {list(result.keys())}")