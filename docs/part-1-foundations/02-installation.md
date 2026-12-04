# 2. Installing and maintaining Bonsai

--8<-- "tested-on.md"

In this chapter you'll install Blender and Bonsai, check that they work, set a few preferences, and learn how to update and what to do when installation fails.

## Install Blender

1. Download Blender **5.2** from [blender.org/download](https://www.blender.org/download/). Bonsai 0.9.0post1 supports Blender 5.1 and 5.2 only.
2. Install it the usual way for your operating system.

!!! tip "No administrator rights?"
    On Windows, choose the **Portable (.zip)** download. Unzip it anywhere you can write to and run `blender.exe` from there. Bonsai installs the same way.

!!! warning "Get Blender from blender.org"
    Builds from Linux package managers, Snap or third-party app stores sometimes leave out Python modules that Bonsai needs, and fail with errors like `No module named 'numpy'`. If you have problems, try the official download first.

## Install Bonsai

Bonsai is distributed through Blender's official extensions platform, so installing it happens inside Blender.

1. Start Blender and open **Edit › Preferences**.
2. Select **Get Extensions** in the left column.
3. If Blender asks, click **Allow Online Access**. Blender needs this to browse the extensions platform.
4. Type **Bonsai** in the search box at the top.
5. Click **Install** next to Bonsai. The download is large (over 100 MB), so give it a minute.
6. When it finishes, Bonsai appears in your list of installed add-ons with its checkbox ticked.

!!! screenshot "Screenshot 02-01 · Bonsai in Get Extensions"
    **File:** `images/02-01-bonsai-in-get-extensions.png`  
    **Setup:** Edit › Preferences › Get Extensions, Allow Online Access on, `Bonsai` typed in the search box, Bonsai shown as installed.  
    **Frame:** Preferences window only.

Close Preferences. Open the **File** menu: you should see new items such as **New IFC Project** and **Open IFC Project**. If they're there, Bonsai is installed.

!!! screenshot "Screenshot 02-02 · File menu with Bonsai's IFC items"
    **File:** `images/02-02-file-menu-with-bonsai-s-ifc-items.png`  
    **Setup:** Fresh session, File menu open.  
    **Frame:** File menu, showing New IFC Project through Import.

### Installing without internet access in Blender

Some company networks block Blender from going online. You can install from a downloaded file instead:

1. On a machine with internet access, download Bonsai for your operating system from [extensions.blender.org/add-ons/bonsai](https://extensions.blender.org/add-ons/bonsai/). There are separate files for Windows, macOS Intel, macOS Apple Silicon and Linux, so pick the right one.
2. Copy the `.zip` to your work machine. Don't unzip it.
3. In Blender, open **Edit › Preferences › Get Extensions**, click the drop-down arrow at the top right, and choose **Install from Disk…**.
4. Select the `.zip` file.

!!! screenshot "Screenshot 02-03 · Install from Disk"
    **File:** `images/02-03-install-from-disk.png`  
    **Setup:** Edit › Preferences › Get Extensions, drop-down arrow at the top right open.  
    **Frame:** Top of the Get Extensions page with the open drop-down and **Install from Disk…** visible.

You can also drag the `.zip` straight onto the Blender window.

## Check your versions

Before you report a problem or follow a version-specific step, check what you're running:

- **Blender version:** shown at the right-hand end of the status bar at the bottom of the window. If it's missing, right-click the status bar and enable it.
- **Bonsai version:** in **Edit › Preferences › Add-ons**, expand **Bonsai**.

!!! screenshot "Screenshot 02-04 · Where to read the versions"
    **File:** `images/02-04-where-to-read-the-versions.png`  
    **Setup:** Two crops: the right-hand end of the Status Bar showing the Blender version; Edit › Preferences › Add-ons with Bonsai expanded showing its version.  
    **Frame:** Status Bar strip; Add-ons entry.

This edition of the book is tested on Bonsai 0.9.0post1 and Blender 5.2.

## Recommended preferences

These settings make day-to-day work safer. Find them in **Edit › Preferences** and save with **Save Preferences** at the bottom left (or turn on auto-save preferences in the same menu).

| Setting | Where | Recommendation | Why |
| --- | --- | --- | --- |
| Undo Steps | System › Memory & Limits | Raise from the default to 100 or more | More room to back out of mistakes. Uses more memory on large models. |
| Interface language | Interface › Translation | English | Almost all Bonsai documentation, forum answers and tutorials use English names. Bonsai's own translations may be incomplete, and mixed-language labels make instructions harder to follow. |
| Resolution scale | Interface › Display | Adjust until text is comfortable | Bonsai's panels are dense, and a slightly larger scale is easier on the eyes. |

!!! warning "Auto Save doesn't protect your IFC"
    Blender's **Save & Load › Auto Save** writes `.blend` files to a temporary folder. Your model lives in the `.ifc` file, and the `.blend` doesn't contain your IFC data (see [Chapter 6](06-first-project.md#saving-ifc-vs-blend)). Leave Auto Save on if you like, but don't rely on it. Save your IFC often with ++ctrl+s++, and from Part 8 on, keep it in Git.

GPU settings, such as enabling OptiX or CUDA under **System › Cycles Render Devices**, only affect rendering. They make no difference to modelling or IFC data, so they're covered in [Visualisation in Cycles](../part-8-extending/46-visualization-in-cycles.md), not here.

## Updating

Bonsai ships a new stable release roughly every two months. To update:

1. Open **Edit › Preferences › Get Extensions**.
2. If an update is available, an **Update** button appears next to Bonsai. Click it.
3. Restart Blender.

!!! screenshot "Screenshot 02-05 · Update button for Bonsai"
    **File:** `images/02-05-update-button-for-bonsai.png`  
    **Setup:** Only possible when an update is available. Capture at the next release, or skip.  
    **Frame:** Bonsai row in Get Extensions with the **Update** button.

!!! tip
    Read the release notes on the [OSArch forum](https://community.osarch.org/) before updating in the middle of a project, and save a copy of your IFC first. Bonsai is still pre-1.0 software, and behavior does change between releases.

### Unstable (daily) builds

The Bonsai developers publish a daily build for people who want the newest fixes and are willing to hit new bugs. Installation is described in the official [developer installation guide](https://docs.bonsaibim.org/studio/guides/development/installation.html). This book doesn't follow the daily builds. If you use one, expect some steps to differ.

## When installation goes wrong

1. **Restart Blender.** It sounds trivial, but it fixes a surprising number of first-run problems.
2. **Check the Blender version.** Bonsai 0.9.0post1 needs Blender 5.1 or 5.2. A newer or older Blender may refuse to install it or install it and then fail.
3. **Try a clean environment.** Other add-ons can conflict with Bonsai. Find your Blender configuration folder, rename the folder for your version (for example `5.2` to `5.2_backup`), restart Blender, and install Bonsai again. If that works, re-enable your other add-ons one at a time to find the conflict. Rename the folder back to restore your old setup.
4. **"Bonsai installed for wrong Python version."** Your download doesn't match the Python inside your Blender. Uninstall Bonsai and install the build that matches. The extensions platform normally picks the right one automatically, and builds for other Python versions are on the [IfcOpenShell GitHub releases page](https://github.com/IfcOpenShell/IfcOpenShell/releases).
5. **Ask for help.** The [OSArch live chat](https://osarch.org/chat) and [forum](https://community.osarch.org/) are where Bonsai developers and experienced users answer questions.

## When Bonsai shows an error

Bonsai is still alpha-quality software, and sometimes an operation fails with an error box full of Python. When that happens:

1. Click **Copy Error Message To Clipboard**.
2. Save your work under a *new* file name if you can, so you don't overwrite a good file with a damaged one.
3. Report the bug at [github.com/IfcOpenShell/IfcOpenShell/issues](https://github.com/IfcOpenShell/IfcOpenShell/issues/new). Paste the error, say what you were doing, and attach the IFC or screenshots if you can share them.

!!! screenshot "Screenshot 02-06 · Bonsai error dialog"
    **File:** `images/02-06-bonsai-error-dialog.png`  
    **Setup:** Optional. Any Bonsai error popup showing **Copy Error Message To Clipboard**.  
    **Frame:** The error popup only.

Reporting bugs is how Bonsai gets better. The developers are responsive, and a clear report with a sample file usually gets fixed quickly.

Next: [The Bonsai interface](03-interface.md).
