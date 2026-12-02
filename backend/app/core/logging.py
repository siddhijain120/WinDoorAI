import logging

#configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

#create application logger
logger = logging.getLogger("windoor_ai")
