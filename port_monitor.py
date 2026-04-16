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
    log.info("Port Monitoring Started")
    core.openflow.addListenerByName("PortStatus", _handle_PortStatus)
