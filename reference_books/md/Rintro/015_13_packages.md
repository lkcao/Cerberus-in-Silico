# 13 Packages

Source: R Core Team, An Introduction to R (R manual). PDF pages 81-83. Cite as [Rintro/015_13_packages.md p.N].

<!-- p.81 -->
75
13 Packages
All R functions and datasets are stored in packages. Only when a package is loaded are its
contents available. This is done both for efficiency (the full list would take more memory and
would take longer to search than a subset), and to aid package developers, who are protected
from name clashes with other code. The process of developing packages is described in Section
“Creating R packages” in Writing R Extensions. Here, we will describe them from a user’s point
of view.
To see which packages are installed at your site, issue the command
> library()
with no arguments. To load a particular package (e.g., the boot (https://CRAN.R-project.
org/package=boot) package containing functions from Davison & Hinkley (1997)), use a com-
mand like
> library(boot)
Users connected to the Internet can use the install.packages() and update.packages()
functions (available through the Packages menu in the Windows and macOS GUIs, see Section
“Installing packages” in R Installation and Administration) to install and update packages.
To see which packages are currently loaded, use
> search()
to display the search list. Some packages may be loaded but not available on the search list (see
Section 13.3 [Namespaces], page 75): these will be included in the list given by
> loadedNamespaces()
To see a list of all available help topics in an installed package, use
> help.start()
to start the HTML help system, and then navigate to the package listing in the Reference
section.
13.1 Standard packages
The standard (or base) packages are considered part of the R source code. They contain the
basic functions that allow R to work, and the datasets and standard statistical and graphical
functions that are described in this manual. They should be automatically available in any R
installation. For a complete list, see Section “Which add-on packages exist for R?” in R FAQ.
13.2 Contributed packages and CRAN
There are thousands of contributed packages for R, written by many different authors. Some
of these packages implement specialized statistical methods, others give access to data or hard-
ware, and others are designed to complement textbooks. Some (the recommended packages) are
distributed with every binary distribution of R. Most are available for download from CRAN
(https://CRAN.R-project.org/ and its mirrors) and other repositories such as Bioconductor
(https://www.bioconductor.org/). The R FAQ contains a list of CRAN packages current at
the time of release, but the collection of available packages changes very frequently.
13.3 Namespaces
Packages have namespaces, which do three things: they allow the package writer to hide functions
and data that are meant only for internal use, they prevent functions from breaking when a user
(or other package writer) picks a name that clashes with one in the package, and they provide
a way to refer to an object within a particular package.

<!-- p.82 -->
Chapter 13: Packages
76
For example, t() is the transpose function in R, but users might define their own function
named t. Namespaces prevent the user’s definition from taking precedence, and breaking every
function that tries to transpose a matrix.
There are two operators that work with namespaces. The double-colon operator :: selects
definitions from a particular namespace.
In the example above, the transpose function will
always be available as base::t, because it is defined in the base package. Only functions that
are exported from the package can be retrieved in this way.
The triple-colon operator ::: may be seen in a few places in R code:
it acts like the
double-colon operator but also allows access to hidden objects. Users are more likely to use
the getAnywhere() function, which searches multiple packages.
Packages are often inter-dependent, and loading one may cause others to be automatically
loaded. The colon operators described above will also cause automatic loading of the associated
package. When packages with namespaces are loaded automatically they are not added to the
search list.

<!-- p.83 -->
77
14 OS facilities
R has quite extensive facilities to access the OS under which it is running: this allows it to be
used as a scripting language and that ability is much used by R itself, for example to install
packages.
Because R’s own scripts need to work across all platforms, considerable effort has gone into
make the scripting facilities as platform-independent as is feasible.
14.1 Files and directories
There are many functions to manipulate files and directories. Here are pointers to some of the
more commonly used ones.
To create an (empty) file or directory, use file.create or dir.create.
(These are the
analogues of the POSIX utilities touch and mkdir.) For temporary files and directories in the
R session directory see tempfile.
Files can be removed by either file.remove or unlink: the latter can remove directory
trees.
For directory listings use list.files (also available as dir) or list.dirs. These can select
files using a regular expression: to select by wildcards use Sys.glob.
Many types of information on a filepath (including for example if it is a file or directory) can
be found by file.info.
There are several ways to find out if a file ‘exists’ (a file can exist on the filesystem and not
be visible to the current user). There are functions file.exists, file.access and file_test
with various versions of this test: file_test is a version of the POSIX test command for those
familiar with shell scripting.
Function file.copy is the R analogue of the POSIX command cp.
Choosing files can be done interactively by file.choose: the Windows port has the more
versatile functions choose.files and choose.dir and there are similar functions in the tcltk
package: tk_choose.files and tk_choose.dir.
Functions file.show and file.edit will display and edit one or more files in a way appro-
priate to the R port, using the facilities of a console (such as RGui on Windows or R.app on
macOS) if one is in use.
There is some support for links in the filesystem: see functions file.link and Sys.readlink.
14.2 Filepaths
With a few exceptions, R relies on the underlying OS functions to manipulate filepaths. Some
aspects of this are allowed to depend on the OS, and do, even down to the version of the OS.
There are POSIX standards for how OSes should interpret filepaths and many R users assume
POSIX compliance: but Windows does not claim to be compliant and other OSes may be less
than completely compliant.
The following are some issues which have been encountered with filepaths.
• POSIX filesystems are case-sensitive, so foo.png and Foo.PNG are different files. However,
the defaults on Windows and macOS are to be case-insensitive, and FAT filesystems (com-
monly used on removable storage) are not normally case-sensitive (and all filepaths may be
mapped to lower case).
• Almost all the Windows’ OS services support the use of slash or backslash as the filepath
separator, and R converts the known exceptions to the form required by Windows.
