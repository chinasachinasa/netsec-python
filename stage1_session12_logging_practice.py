import logging

logging.basicConfig(
    filename="network_monitor.log",
    filemode="a",
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

router_logger = logging.getLogger("router_monitor")
switch_logger = logging.getLogger("switch_monitor")

router_logger.info("Router R1 monitoring started")
router_logger.warning("Router R1 response is slow")
router_logger.error("Router R1 connection failed")

switch_logger.info("Switch SW1 monitoring started")
switch_logger.warning("Switch SW1 response is slow")
switch_logger.error("Switch SW1 connection failed")