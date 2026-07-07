import logging

logging.basicConfig(

    filename="smart_noc.log",

    level=logging.INFO,

    format="%(asctime)s %(levelname)s %(message)s"

)

logger = logging.getLogger(__name__)