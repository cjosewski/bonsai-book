# Start the capture Blender: a portable Blender 5.2.5 with its own, empty user profile,
# so only Bonsai and the remote-control add-on are installed, with the default theme.
# Adjust $blender and $root to where you unpacked them.
#
# Licence: GPL-3.0-or-later.

$blender = 'D:\BonsaiCapture\blender-5.2.5-windows-x64\blender.exe'
$root = 'D:\BonsaiCapture\profile'

$env:BLENDER_USER_CONFIG = "$root\config"
$env:BLENDER_USER_SCRIPTS = "$root\scripts"
$env:BLENDER_USER_EXTENSIONS = "$root\extensions"
$env:BLENDER_USER_DATAFILES = "$root\datafiles"

# --enable-event-simulate keeps Blender from reading the real mouse and keyboard,
# so scripted screenshots can't be disturbed by someone using the computer.
# The timer starts the remote-control server three seconds after launch.
Start-Process $blender -ArgumentList '--enable-event-simulate', '--python-expr', '"import bpy; bpy.app.timers.register(lambda: (bpy.ops.blendermcp.start_server(), None)[1], first_interval=3.0)"'
