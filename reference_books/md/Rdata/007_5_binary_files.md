# 5 Binary files

Source: R Core Team, R Data Import/Export (R manual). PDF pages 24-25. Cite as [Rdata/007_5_binary_files.md p.N].

<!-- p.24 -->
20
5 Binary files
Binary connections (Chapter 7 [Connections], page 22) are now the preferred way to handle
binary files.
5.1 Binary data formats
Packages h5 (https://CRAN.R-project.org/package=h5), Bioconductor’s rhdf5, RNetCDF
(https://CRAN.R-project.org/package=RNetCDF) and ncdf4 (https://CRAN.
R-project.org/package=ncdf4) on CRAN provide interfaces to NASA’s HDF5 (Hierarchical
Data Format, see https://www.hdfgroup.org/wp-content/uploads/2017/07/HDF5.pdf) and
to UCAR’s netCDF data files (network Common Data Form, see https://www.unidata.ucar.
edu/software/netcdf).
Both of these are systems to store scientific data in array-oriented ways, including descrip-
tions, labels, formats, units, . . .. HDF5 also allows groups of arrays, and the R interface maps
lists to HDF5 groups, and can write numeric and character vectors and matrices.
NetCDF’s version 4 format (confusingly, implemented in netCDF 4.1.1 and later, but not in
4.0.1) includes the use of various HDF5 formats. This is handled by package ncdf4 (https://
CRAN.R-project.org/package=ncdf4) whereas RNetCDF (https://CRAN.R-project.org/
package=RNetCDF) handles version 3 files.
The availability of software to support these formats is somewhat limited by platform, espe-
cially on Windows.
5.2 dBase files (DBF)
dBase was a DOS program written by Ashton-Tate and later owned by Borland which has a
binary flat-file format that became popular, with file extension .dbf. It has been adopted for
the ’Xbase’ family of databases, covering dBase, Clipper, FoxPro and their Windows equiv-
alents Visual dBase, Visual Objects and Visual FoxPro (see https://www.clicketyclick.
dk/databases/xbase/format/).
A dBase file contains a header and then a series of fields
and so is most similar to an R data frame.
The data itself is stored in text format, and
can include character, logical and numeric fields, and other types in later versions (see for
example https://www.loc.gov/preservation/digital/formats/fdd/fdd000325.shtml and
https://www.clicketyclick.dk/databases/xbase/format/index.html).
Functions read.dbf and write.dbf provide ways to read and write basic DBF files on
all R platforms. For Windows users odbcConnectDbase in package RODBC (https://CRAN.
R-project.org/package=RODBC) provides more comprehensive facilities to read DBF files
via Microsoft’s dBase ODBC driver (and the Visual FoxPro driver can also be used via
odbcDriverConnect).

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
