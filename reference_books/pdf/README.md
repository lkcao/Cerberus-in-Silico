# Source PDFs

Empty in the repository. `setup.sh fetch <ID>` saves each downloaded book here before it is split into section files under `../md/<ID>/`, and `setup.sh add <file.pdf>` copies your own documents here.

A catalog entry that cannot be downloaded automatically (a subscription title, or a page that refuses scripted downloads) is reported with its source page and the file name to save it under; then run `booklib.py build <ID>`.
