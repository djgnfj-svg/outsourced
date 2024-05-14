import cpuinfo
import hashlib

def get_cpu_id():
    # Get CPU information
    info = cpuinfo.get_cpu_info()
    cpu_id = info.get('brand_raw', '')  # Using CPU brand as an example ID
    return cpu_id

def create_license_file(cpu_id):
    # Generate a hash value based on the CPU ID
    license_key = hashlib.sha256(cpu_id.encode()).hexdigest()
    with open('license.lic', 'w') as file:
        file.write(license_key)

def verify_license():
    cpu_id = get_cpu_id()
    expected_license_key = hashlib.sha256(cpu_id.encode()).hexdigest()
    try:
        with open('license.lic', 'r') as file:
            actual_license_key = file.read()
            return actual_license_key == expected_license_key
    except FileNotFoundError:
        return False

# Add the license creation and checking functionality in your main application entry
def main():
    if not verify_license():
        print("라이센스 검증에 실패했습니다. 이 프로그램은 해당 컴퓨터에서만 실행이 허용됩니다.")
        return
    
    # Your program's main logic starts here
    print("앙")

if __name__ == "__main__":
    main()