# 6 Image files

Source: R Core Team, R Data Import/Export (R manual). PDF pages 25-26. Cite as [Rdata/008_6_image_files.md p.N].

<!-- p.25 -->
21
6 Image files
A particular class of binary files are those representing images, and a not uncommon request is
to read such a file into R as a matrix.
There are many formats for image files (most with lots of variants), and it may be necessary
to use external conversion software to first convert the image into one of the formats for which
a package currently provides an R reader. A versatile example of such software is ImageMagick
and its fork GraphicsMagick. These provide command-line programs convert and gm convert
to convert images from one format to another: what formats they can input is determined when
they are compiled, and the supported formats can be listed by e.g. convert -list format.
Package pixmap (https://CRAN.R-project.org/package=pixmap) has a function read.pnm
to read ‘portable anymap’ images in PBM (black/white), PGM (grey) and PPM (RGB colour)
formats. These are also known as ‘netpbm’ formats.
Packages bmp (https://CRAN.R-project.org/package=bmp), jpeg (https://
CRAN.R-project.org/package=jpeg) and png (https://CRAN.R-project.org/package=png)
read the formats after which they are named.
See also packages biOps (https://CRAN.
R-project.org/package=biOps) and Momocs (https://CRAN.R-project.org/
package=Momocs), and Bioconductor package EBImage.
TIFF is more a meta-format, a wrapper within which a very large variety of image for-
mats can be embedded. Packages rtiff (https://CRAN.R-project.org/package=rtiff) and
tiff (https://CRAN.R-project.org/package=tiff) can read some of the sub-formats (depend-
ing on the external libtiff software against which they are compiled). There some facilities
for specialized sub-formats, for example in Bioconductor package beadarray.
Raster files are common in the geographical sciences, and package rgdal (https://CRAN.
R-project.org/package=rgdal) provides an interface to GDAL which provides some facilities
of its own to read raster files and links to many others. Which formats it supports is deter-
mined when GDAL is compiled: use gdalDrivers() to see what these are for the build you are
using. It can be useful for uncommon formats such as JPEG 2000 (which is a different format
from JPEG, and not currently supported in the macOS nor Windows binary versions of rgdal
(https://CRAN.R-project.org/package=rgdal)).

<!-- p.26 -->
22
7 Connections
Connections are used in R in the sense of Chambers (1998) and Ripley (2001), a set of functions
to replace the use of file names by a flexible interface to file-like objects.
7.1 Types of connections
The most familiar type of connection will be a file, and file connections are created by function
file. File connections can (if the OS will allow it for the particular file) be opened for reading
or writing or appending, in text or binary mode. In fact, files can be opened for both reading
and writing, and R keeps a separate file position for reading and writing.
Note that by default a connection is not opened when it is created. The rule is that a function
using a connection should open a connection (needed) if the connection is not already open, and
close a connection after use if it opened it. In brief, leave the connection in the state you found
it in. There are generic functions open and close with methods to explicitly open and close
connections.
Files compressed via the algorithm used by gzip can be used as connections created by the
function gzfile, whereas files compressed by bzip2 can be used via bzfile.
Unix programmers are used to dealing with special files stdin, stdout and stderr. These
exist as terminal connections in R. They may be normal files, but they might also refer to input
from and output to a GUI console. (Even with the standard Unix R interface, stdin refers to
the lines submitted from readline rather than a file.)
The three terminal connections are always open, and cannot be opened or closed. stdout
and stderr are conventionally used for normal output and error messages respectively. They
may normally go to the same place, but whereas normal output can be re-directed by a call
to sink, error output is sent to stderr unless re-directed by sink, type="message"). Note
carefully the language used here: the connections cannot be re-directed, but output can be sent
to other connections.
Text connections are another source of input. They allow R character vectors to be read as
if the lines were being read from a text file. A text connection is created and opened by a call to
textConnection, which copies the current contents of the character vector to an internal buffer
at the time of creation.
Text connections can also be used to capture R output to a character vector. textConnection
can be asked to create a new character object or append to an existing one, in both cases in the
user’s workspace. The connection is opened by the call to textConnection, and at all times the
complete lines output to the connection are available in the R object. Closing the connection
writes any remaining output to a final element of the character vector.
Pipes are a special form of file that connects to another process, and pipe connections are
created by the function pipe. Opening a pipe connection for writing (it makes no sense to
append to a pipe) runs an OS command, and connects its standard input to whatever R then
writes to that connection. Conversely, opening a pipe connection for input runs an OS command
and makes its standard output available for R input from that connection.
URLs of types ‘http://’, ‘https://’, ‘ftp://’ and ‘file://’ can be read from using the
function url. For convenience, file will also accept these as the file specification and call url.
Sockets can also be used as connections via function socketConnection on platforms which
support Berkeley-like sockets (most Unix systems, Linux and Windows). Sockets can be written
to or read from, and both client and server sockets can be used.
