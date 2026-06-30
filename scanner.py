import platform
import socket
import os

# ===== Colors =====
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"


# ===== Banner =====
def banner():
    print("\n" + "=" * 55)
    print(RED + "        Ghost Scanner PRO" + RESET)
    print(RED + "     Mobile Security Toolkit" + RESET)
    print(RED + "        Author: TheGhost" + RESET)
    print("=" * 55)


# ===== System Info =====
def system_info():
    print("\n===== System Info =====")
    print("System:", platform.system())
    print("Release:", platform.release())
    print("Machine:", platform.machine())
    print("Processor:", platform.processor() or "Unknown")


# ===== Storage Info =====
def storage_info():
    stat = os.statvfs("/data/data/com.termux/files/home")

    total = stat.f_frsize * stat.f_blocks
    free = stat.f_frsize * stat.f_bavail
    used = total - free

    gb = 1024 ** 3

    print("\n===== Storage Info =====")
    print("Total Storage:", round(total / gb, 2), "GB")
    print("Used Storage:", round(used / gb, 2), "GB")
    print("Free Storage:", round(free / gb, 2), "GB")

    return {
        "total": total / gb,
        "used": used / gb,
        "free": free / gb
    }


# ===== Network Info =====
def network_info():
    print("\n===== Network Info =====")

    hostname = socket.gethostname()
    print("Hostname:", hostname)

    local_ip = socket.gethostbyname(hostname)
    print("Local IP:", local_ip)

    try:
        external_ip = os.popen("curl -s ifconfig.me").read().strip()
    except:
        external_ip = "Unavailable"

    print("External IP:", external_ip)

    return local_ip, external_ip


# ===== Port Scan =====
def port_scan():
    print("\n===== Port Scan =====")

    target = "127.0.0.1"
    open_ports = []

    for port in range(20, 300):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.2)

        if s.connect_ex((target, port)) == 0:
            print(GREEN + f"[OPEN] Port {port}" + RESET)
            open_ports.append(port)

        s.close()

    print("Total Open Ports:", len(open_ports))
    return open_ports


# ===== Analysis =====
def analysis(local_ip, open_ports, storage):
    print("\n===== Smart Analysis =====")

    risk = 0

    if "127.0.0.1" in str(local_ip):
        risk += 1

    if len(open_ports) > 0:
        risk += 2

    if storage["free"] < 2:
        risk += 1

    if risk == 0:
        print(GREEN + "LOW RISK 🟢" + RESET)
    elif risk <= 2:
        print(YELLOW + "MEDIUM RISK 🟡" + RESET)
    else:
        print(RED + "HIGH RISK 🔴" + RESET)

    return risk


# ===== Report File =====
def save_report(local_ip, external_ip, ports, storage, risk):
    with open("report.txt", "w") as f:
        f.write("===== Ghost Scanner Report =====\n\n")

        f.write("[SYSTEM]\n")
        f.write(f"OS: {platform.system()}\n")
        f.write(f"Release: {platform.release()}\n")
        f.write(f"Machine: {platform.machine()}\n\n")

        f.write("[NETWORK]\n")
        f.write(f"Local IP: {local_ip}\n")
        f.write(f"External IP: {external_ip}\n\n")

        f.write("[STORAGE]\n")
        f.write(f"Total: {storage['total']:.2f} GB\n")
        f.write(f"Used: {storage['used']:.2f} GB\n")
        f.write(f"Free: {storage['free']:.2f} GB\n\n")

        f.write("[PORTS]\n")
        f.write(f"Open Ports: {len(ports)}\n")
        f.write(f"List: {ports}\n\n")

        f.write("[SECURITY]\n")

        if risk == 0:
            f.write("Risk Level: LOW\n")
        elif risk <= 2:
            f.write("Risk Level: MEDIUM\n")
        else:
            f.write("Risk Level: HIGH\n")


# ===== MENU =====
def menu():
    while True:
        banner()

        print(GREEN + " [1] System Info" + RESET)
        print(GREEN + " [2] Storage Info" + RESET)
        print(GREEN + " [3] Network Info" + RESET)
        print(GREEN + " [4] Port Scan" + RESET)
        print(GREEN + " [5] Full Analysis" + RESET)
        print(YELLOW + " [6] Exit" + RESET)

        choice = input("\nChoose option: ")

        if choice == "1":
            system_info()

        elif choice == "2":
            storage_info()

        elif choice == "3":
            network_info()

        elif choice == "4":
            port_scan()

        elif choice == "5":
            local_ip, external_ip = network_info()
            storage = storage_info()
            ports = port_scan()

            risk = analysis(local_ip, ports, storage)
            save_report(local_ip, external_ip, ports, storage, risk)

            print("\nReport saved as report.txt 📄")

        elif choice == "6":
            print(YELLOW + "Goodbye 👋" + RESET)
            break

        else:
            print(RED + "Invalid choice ❌" + RESET)

        input("\nPress Enter to continue...")


# ===== RUN =====
if __name__ == "__main__":
    menu()
