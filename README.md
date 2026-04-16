# Port-Status-Monitoring-Tool-using-SDN (Mininet + POX)
SDN-based Port Status Monitoring Tool using Mininet and POX that detects and logs real-time switch port up/down events.

---

## 📌 Problem Statement

In traditional networks, detecting link failures or port status changes is difficult due to the lack of centralized control and visibility.

This project implements a **Software Defined Networking (SDN)** solution to monitor switch port status in real-time. The system detects when a port goes **UP or DOWN** and logs the event using a centralized controller.

---

## 🎯 Objective

* Monitor switch port status (UP/DOWN)
* Detect link failures in real-time
* Log port status changes using SDN controller
* Demonstrate network behavior under normal and failure conditions

---

## 🧠 Concepts Used

* Software Defined Networking (SDN)
* OpenFlow Protocol
* POX Controller
* Mininet Network Emulator
* Event-driven programming (PortStatus events)

---

## 🏗️ System Architecture

```
Mininet Hosts → Open vSwitch → POX Controller → Port Monitoring Logic
```

---

## ⚙️ Tools & Technologies

* **Mininet** – Network simulation
* **POX Controller** – SDN controller
* **OpenFlow** – Communication protocol
* **Python** – Controller logic

---

## 🚀 Setup Instructions

### 1️⃣ Install Mininet

```bash
sudo apt update
sudo apt install mininet -y
```

---

### 2️⃣ Install POX

```bash
cd ~/Desktop
git clone https://github.com/noxrepo/pox.git
```

---

### 3️⃣ Create Port Monitoring Module

```bash
cd ~/Desktop/pox/pox/ext
nano port_monitor.py
```

Paste the following code:

```python
from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

def _handle_PortStatus(event):
    port = event.ofp.desc.port_no
    state = event.ofp.desc.state

    if state == 1:
        log.info(f"PORT {port} DOWN")
    else:
        log.info(f"PORT {port} UP")

def launch():
    log.info("Port Monitoring Tool Started")
    core.openflow.addListenerByName("PortStatus", _handle_PortStatus)
```

---

### 4️⃣ Run POX Controller

```bash
cd ~/Desktop/pox
./pox.py log.level --DEBUG openflow.of_01 forwarding.l2_learning ext.port_monitor
```

---

### 5️⃣ Run Mininet

Open a new terminal:

```bash
sudo mn --topo single,3 --controller remote
```

---

## 🧪 Test Scenarios

---

### ✅ 1. Normal Network Operation

```bash
pingall
```

✔ All hosts are reachable
✔ 0% packet loss

📸 Screenshot:
<img width="674" height="167" alt="normal_ping" src="https://github.com/user-attachments/assets/1ceb388a-7fc5-491a-80ba-0478a5a647b5" />


---

### 🔴 2. Link Failure (Port Down)

```bash
link s1 h1 down
pingall
```

✔ Packet loss observed
✔ Controller detects port down

📸 Screenshots:
<img width="956" height="293" alt="ping_failure" src="https://github.com/user-attachments/assets/5eefabe8-8141-4e0b-813d-f6d7a441c1a3" />

<img width="502" height="139" alt="link_down_command" src="https://github.com/user-attachments/assets/8b975380-f184-4018-99c7-c28f11f35ef5" />


---

### 🟢 3. Link Recovery (Port Up)

```bash
link s1 h1 up
pingall
```

✔ Network restored
✔ Controller detects port up

📸 Screenshots:
<img width="520" height="165" alt="reconnection" src="https://github.com/user-attachments/assets/06dedaf8-157e-4e80-b136-dd971ce2282e" />
<img width="950" height="522" alt="recovery_of_connection" src="https://github.com/user-attachments/assets/2708680a-57e3-46a2-9988-a506b88bd234" />


---

## 📊 Observations

* When the link is down, communication fails between hosts
* The controller logs the port status change instantly
* When the link is restored, connectivity is re-established
* SDN enables centralized monitoring and control

---

## 📸 Additional Screenshots

### Controller Initialization

<img width="1161" height="269" alt="controller_started" src="https://github.com/user-attachments/assets/8f1968ad-5b91-4ead-bbf2-1cfaf1184088" />


### Mininet Topology
<img width="746" height="458" alt="topology_created" src="https://github.com/user-attachments/assets/7266b2f3-38c4-40a7-807d-30df5c6479af" />


## 💡 Key Learning

* Separation of control plane and data plane
* Real-time network monitoring using SDN
* Event-driven architecture in controllers
* Practical understanding of OpenFlow communication


---

## 📌 Conclusion

The project successfully demonstrates how SDN can be used to monitor network behavior dynamically. It highlights the advantages of centralized control in detecting failures and improving network observability.

