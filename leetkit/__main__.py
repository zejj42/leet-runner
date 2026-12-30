import sys

from .cli import main
from .migrate import bring_in_old_work, rename_off_list_folders
from .notice import announce

bring_in_old_work()
rename_off_list_folders()
try:
    sys.exit(main())
except SystemExit:                                          # how every command ends, short of a crash or Ctrl-C
    announce(sys.argv[1] if len(sys.argv) > 1 else "")
    raise
