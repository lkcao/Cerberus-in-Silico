# 3 Importing from other statistical systems

Source: R Core Team, R Data Import/Export (R manual). PDF pages 16-18. Cite as [Rdata/005_3_importing_from_other_statistical_systems.md p.N].

<!-- p.16 -->
12
3 Importing from other statistical systems
In this chapter we consider the problem of reading a binary data file written by another statistical
system. This is often best avoided, but may be unavoidable if the originating system is not
available.
In all cases the facilities described were written for data files from specific versions of the
other system (often in the early 2000s), and have not necessarily been updated for the most
recent versions of the other system.
3.1 EpiInfo, Minitab, S-PLUS, SAS, SPSS, Stata, Systat
The recommended package foreign (https://CRAN.R-project.org/package=foreign) pro-
vides import facilities for files produced by these statistical systems, and for export to Stata.
In some cases these functions may require substantially less memory than read.table would.
write.foreign (See Section 1.2 [Export to text files], page 3) provides an export mechanism
with support currently for SAS, SPSS and Stata.
EpiInfo versions 5 and 6 stored data in a self-describing fixed-width text format.
read.epiinfo will read these .REC files into an R data frame. EpiData also produces data in
this format.
Function read.mtp imports a ‘Minitab Portable Worksheet’. This returns the components
of the worksheet as an R list.
Function read.xport reads a file in SAS Transport (XPORT) format and return a list of
data frames. If SAS is available on your system, function read.ssd can be used to create and
run a SAS script that saves a SAS permanent dataset (.ssd or .sas7bdat) in Transport format.
It then calls read.xport to read the resulting file. (Package Hmisc (https://CRAN.R-project.
org/package=Hmisc) has a similar function sas.get, also running SAS.) For those without ac-
cess to SAS but running on Windows, the SAS System Viewer (a zero-cost download) can be
used to open SAS datasets and export them to e.g. .csv format.
Function read.S which can read binary objects produced by S-PLUS 3.x, 4.x or 2000 on
(32-bit) Unix or Windows (and can read them on a different OS). This is able to read many but
not all S objects: in particular it can read vectors, matrices and data frames and lists containing
those.
Function data.restore reads S-PLUS data dumps (created by data.dump) with the same
restrictions (except that dumps from the Alpha platform can also be read). It should be possible
to read data dumps from S-PLUS 5.x and later written with data.dump(oldStyle=T).
If you have access to S-PLUS, it is usually more reliable to dump the object(s) in S-PLUS
and source the dump file in R. For S-PLUS 5.x and later you may need to use dump(...,
oldStyle=T), and to read in very large objects it may be preferable to use the dump file as a
batch script rather than use the source function.
Function read.spss can read files created by the ‘save’ and ‘export’ commands in SPSS. It
returns a list with one component for each variable in the saved data set. SPSS variables with
value labels are optionally converted to R factors.
SPSS Data Entry is an application for creating data entry forms. By default it creates data
files with extra formatting information that read.spss cannot handle, but it is possible to
export the data in an ordinary SPSS format.
Some third-party applications claim to produce data ‘in SPSS format’ but with differences
in the formats: read.spss may or may not be able to handle these.
Stata .dta files are a binary file format.
Files from versions 5 up to 12 of Stata can
be read and written by functions read.dta and write.dta.
Stata variables with value la-
bels are optionally converted to (and from) R factors.
For Stata versions 13 and later

<!-- p.17 -->
Chapter 3: Importing from other statistical systems
13
see CRAN packages readstata13 (https://CRAN.R-project.org/package=readstata13) and
haven (https://CRAN.R-project.org/package=haven).
read.systat reads those Systat SAVE files that are rectangular data files (mtype = 1) written
on little-endian machines (such as from Windows). These have extension .sys or (more recently)
.syd.
3.2 Octave
Octave is a numerical linear algebra system (https://octave.org/), and function read.octave
in package foreign (https://CRAN.R-project.org/package=foreign) can read in files in Oc-
tave text data format created using the Octave command save -ascii, with support for most
of the common types of variables, including the standard atomic (real and complex scalars, ma-
trices, and N-d arrays, strings, ranges, and boolean scalars and matrices) and recursive (structs,
cells, and lists) ones.

<!-- p.18 -->
14
4 Relational databases
4.1 Why use a database?
There are limitations on the types of data that R handles well. Since all data being manipulated
by R are resident in memory, and several copies of the data can be created during execution of
a function, R is not well suited to extremely large data sets. Data objects that are more than
a (few) hundred megabytes in size can cause R to run out of memory, particularly on a 32-bit
operating system.
R does not easily support concurrent access to data.
That is, if more than one user is
accessing, and perhaps updating, the same data, the changes made by one user will not be
visible to the others.
R does support persistence of data, in that you can save a data object or an entire worksheet
from one session and restore it at the subsequent session, but the format of the stored data is
specific to R and not easily manipulated by other systems.
Database management systems (DBMSs) and, in particular, relational DBMSs (RDBMSs)
are designed to do all of these things well. Their strengths are
1. To provide fast access to selected parts of large databases.
2. Powerful ways to summarize and cross-tabulate columns in databases.
3. Store data in more organized ways than the rectangular grid model of spreadsheets and R
data frames.
4. Concurrent access from multiple clients running on multiple hosts while enforcing security
constraints on access to the data.
5. Ability to act as a server to a wide range of clients.
The sort of statistical applications for which DBMS might be used are to extract a 10%
sample of the data, to cross-tabulate data to produce a multi-dimensional contingency table,
and to extract data group by group from a database for separate analysis.
Increasingly OSes are themselves making use of DBMSs for these reasons, so it is nowa-
days likely that one will be already installed on your (non-Windows) OS. Akonadi (https://
en.wikipedia.org/wiki/Akonadi) is used by KDE4 to store personal information.
Several
macOS applications, including Mail and Address Book, use SQLite.
4.2 Overview of RDBMSs
Traditionally there had been large (and expensive) commercial RDBMSs (Informix (https://
www.ibm.com/products/informix); Oracle (https://www.oracle.com); Sybase; IBM’s DB2
(https://www.ibm.com/products/db2); Microsoft SQL Server (https://www.microsoft.com/
sql-server/) on Windows) and academic and small-system databases (such as MySQL1, Post-
greSQL, Microsoft Access, . . .), the former marked out by much greater emphasis on data
security features. The line is blurring, with MySQL and PostgreSQL having more and more
high-end features, and free ‘express’ versions being made available for the commercial DBMSs.
There are other commonly used data sources, including spreadsheets, non-relational
databases and even text files (possibly compressed). Open Database Connectivity (ODBC) is
a standard to use all of these data sources. It originated on Windows (see https://learn.
microsoft.com/en-us/sql/odbc/microsoft-open-database-connectivity-odbc)
but
is
also implemented on Linux/Unix/macOS.
1 and forks, notably MariaDB.
