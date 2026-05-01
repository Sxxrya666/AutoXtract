# ROADMAP

## v1 (windows only)
- [x] i want to first keep on listening on a particular directory
- [x] whenever a new zip file or previous zip files exist, just unzip them using the func that i have created. 
- [x] allows to select multiple folder locations at once

- [] add a database and save folder location, timestamp, update time, etc with optimization to be fast. indexed

## v2 
- [] UI: enable or disable the listener
- [] UI: change the option to unzip multiple files concurrently or one at a time 
- [] UI: toggle option to stop listening to all files
- [] UI: have the option to use the gui or cli to control the behavior of the tool/agent  
- [] UI: play sound whenever a new zip file is detected, unzipped, and finished. toggle to disable and enable for each of it.
- [] support for multi split zip files (eg: .zip.001, .zip.002 etc)
    - [x] handle valid and sequential multipart files for any errors
    - [] handle for any active downloading files (in binary state) to be ignored. check individual zip file for information completeness 
- [] add some msi type installer after releasing the pre-compiled binary (.exe support for now) 
- [] handle password based archives. 
- [] handle nested archives (by scanning folders within folders only for latest unarchived folders)

## v3  (ui improvements)

- [] UI: send a system notification (or GUI apps) to user saying 'detected, unzipping and other things' etc 
- [] UI: dropdown to let me as a user choose verbosity levels for notification/logs 
- [] UI: option to make the program persistent. must be running even if the pc restarts
- [] UI: show tick mark in the selection folder with green check to indicate the folder is already selected

# v4

- [] run the program after build as a service using NSSM 
- [] OPTIMIZATION: if there is no activity for more than a set amount of time (say 2 minutes), just sleep the program. but wake the program whenever any file is being written in a directory
- [] OPTIMIZATION: if any process is eating more cpu than this program, then offload/reduce the workload or something to not work too much and eat up RAM  
- [] OPTIMIZATION: add multithreading to make processing faster 
