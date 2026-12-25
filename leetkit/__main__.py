import sys

from .cli import main
from .migrate import bring_in_old_work

bring_in_old_work()
sys.exit(main())
