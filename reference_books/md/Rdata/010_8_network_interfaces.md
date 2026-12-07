# 8 Network interfaces

Source: R Core Team, R Data Import/Export (R manual). PDF pages 30-31. Cite as [Rdata/010_8_network_interfaces.md p.N].

<!-- p.30 -->
26
8 Network interfaces
Some limited facilities are available to exchange data at a lower level across network connections.
8.1 Reading from sockets
Base R comes with some facilities to communicate via BSD sockets on systems that support
them (including the common Linux, Unix and Windows ports of R). One potential problem
with using sockets is that these facilities are often blocked for security reasons or to force the
use of Web caches, so these functions may be more useful on an intranet than externally. For
new projects it is suggested that socket connections are used instead.
The
earlier
low-level
interface
is
given
by
functions
make.socket,
read.socket,
write.socket and close.socket.
8.2 Using download.file
Function download.file is provided to read a file from a Web resource via FTP or HTTP
(including HTTPS) and write it to a file.
Often this can be avoided, as functions such as
read.table and scan can read directly from a URL, either by explicitly using url to open a
connection, or implicitly using it by giving a URL as the file argument.

<!-- p.31 -->
27
9 Reading Excel spreadsheets
The most common R data import/export question seems to be ‘how do I read an Excel spread-
sheet’. This chapter collects together advice and options given earlier. Note that most of the
advice is for pre-Excel 2007 spreadsheets and not the later .xlsx format.
The first piece of advice is to avoid doing so if possible! If you have access to Excel, export
the data you want from Excel in tab-delimited or comma-separated form, and use read.delim
or read.csv to import it into R. (You may need to use read.delim2 or read.csv2 in a locale
that uses comma as the decimal point.) Exporting a DIF file and reading it using read.DIF is
another possibility.
If you do not have Excel, many other programs are able to read such spreadsheets and ex-
port in a text format on both Windows and Unix, for example Gnumeric (https://gnome.
pages.gitlab.gnome.org/gnumeric-web/) and OpenOffice (https://www.openoffice.org).
You can also cut-and-paste between the display of a spreadsheet in such a program and R:
read.table will read from the R console or, under Windows, from the clipboard (via file =
"clipboard" or readClipboard). The read.DIF function can also read from the clipboard.
Note that an Excel .xls file is not just a spreadsheet: such files can contain many sheets,
and the sheets can contain formulae, macros and so on. Not all readers can read other than the
first sheet, and may be confused by other contents of the file.
Windows users (of 32-bit R) can use odbcConnectExcel in package RODBC (https://
CRAN.R-project.org/package=RODBC).
This can select rows and columns from any of the
sheets in an Excel spreadsheet file (at least from Excel 97–2003, depending on your ODBC
drivers: by calling odbcConnect directly versions back to Excel 3.0 can be read). The version
odbcConnectExcel2007 will read the Excel 2007 formats as well as earlier ones (provided the
drivers are installed, including with 64-bit Windows R: see Section 4.3.2 [RODBC], page 18).
macOS users can also use RODBC (https://CRAN.R-project.org/package=RODBC) if they
have a suitable driver (e.g. that from Actual Technologies).
Perl users have contributed a module OLE::SpreadSheet::ParseExcel and a program
xls2csv.pl to convert Excel 95–2003 spreadsheets to CSV files.
Package gdata (https://
CRAN.R-project.org/package=gdata) provides a basic wrapper in its read.xls function. With
suitable Perl modules installed this function can also read Excel 2007 spreadsheets.
Packages dataframes2xls (https://CRAN.R-project.org/package=dataframes2xls) and
WriteXLS (https://CRAN.R-project.org/package=WriteXLS) each contain a function to
write one or more data frames to an .xls file, using Python and Perl respectively.
Package xlsx (https://CRAN.R-project.org/package=xlsx) can read and manipulate Ex-
cel 2007 and later spreadsheets: it requires Java.
Package XLConnect (https://CRAN.R-project.org/package=XLConnect) can read, write
and manipulate both Excel 97–2003 and Excel 2007/10 spreadsheets, using Java.
Package readxl (https://CRAN.R-project.org/package=readxl) can read both Excel 97–
2003 and Excel 2007/10 spreadsheets, using an included C library.
