# XIII Visualization > Node Visual Attributes > Color

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 718-722. Cite as [Atlas/376_color.md p.N].

<!-- p.718 -->
718
the atlas for the aspiring network scientist
Degree = 1
Radius = 1
Area = π
Degree = 2
Radius = 2
Area = 4π (!!)
Figure 49.8: A human perceives
a node with radius one as being
of size π, its area. So she will
also perceive a node of radius
two as being of size 4π: double
degree, but four times as large!
11 William S Cleveland and Robert
McGill. Graphical perception: Theory,
experimentation, and application to the
development of graphical methods. Jour-
nal of the American statistical association,
79(387):531–554, 1984
raising that increase by the power of two.
Figure 49.8 shows you why you need to be well aware of the
difference. What you think is a small increase can seem humongous
to your reader.
49.2
Color
The second obvious feature to manage for your nodes is their color. If
we routinely use node sizes for quantitative attributes, we primarily
use node color for qualitative ones. The reason is that, while humans
perceive size as quantitative, color hue is not perceived in the same
way. Cleveland and McGill11 distinguish between different data types
and how much different graphical features are effective for each data
type. Color is good for nominal attributes – categories that cannot
be compared/sorted, like “apple” vs “orange”. Color could be used
for ordinal attributes, that are still categories but can be compared –
for instance days of the week, Monday comes before Tuesday. Color
is terrible for quantitative attributes, for which areas are a more
effective tool. As always, what follows is based on my experience
and, if you want or need more in-depth explanations, you should
check out the paper.
When it comes to network visualization, this implies that we put
nodes into classes and we use colors to emphasize that different
nodes are in different classes. Classical examples can be the node’s
community – Part X –, or its role – Chapter 15. I already mentioned
nodes can have metadata, and these metadata could be categorical.
For instance, in a network connecting online shopping products
because they are co-purchased together you could use the color to
determine their category (outdoors, rather than kitchen, rather than
electrical appliances).
You could still use node color for ordinal attributes, and maybe
for quantities as well, provided that you have clear and intuitive bins.

<!-- p.719 -->
node visual attributes
719
Figure 49.9: (top) A gradient
palette for diverging quantities
and a meaningful middle point
of the spectrum. (bottom) An
intensity gradient, useful to go
from zero to a maximum value
without a meaningful middle
point.
12 Samuel Silva, Beatriz Sousa Santos,
and Joaquim Madeira. Using color in
visualization: A survey. Computers &
Graphics, 35(2):320–333, 2011
The way one would use colors for quantities is by implementing a
gradient. A classical one is a blue-red spectrum for temperatures:
this is a diverging scale that can be useful, e.g., if you have some
sort of correlation data. You have a very precise and semantically
meaningful middle point, and nodes can diverge in either of two
directions, as I show in Figure 49.9 (top). Otherwise, if we’re talking
of a more classical intensity – say how much money a customer spent
in your online shop – you want a simple sequential gradient, just like
the one in Figure 49.9 (bottom).
There are many things you need to take into account when using
colors. One of the trickiest ones is cultural associations12. When you
visualize something, your visualizations come after centuries – if not
millennia – of other people using colors for different tasks. These
usages ingrained in our mind a quick way to decode information.
For instance, we associate red with danger, yellow with caution,
green with “good to go”. Black is death, and – stereotypical – blue
is for boys and pink is for girls. But blue is also Democrat against
red Republican if we’re talking about elections in the US – which,
interestingly, is the opposite of the left-right wing spectrum for
other countries in which red is on the left. It all depends on the
context in which you’re visualizing. Color can aid you in making
your visualization quicker to decode, but if you’re instead using it
differently from a convention it can make things harder.
This doesn’t even take into consideration the deficits in the phys-
ical perception by humans. Just to repeat myself – we are very lim-
ited when it comes to distinguish colors. If you ask your laptop
how many colors there are out there, a popular reaction would be
counting the number of possible RGB combinations and to reply: 16
millions! That would be very wrong for any human with a hint of
common sense. In fact, what I would say is that you should never
use more than nine colors in your visualization, and I’m sure that a
few of my data designer friends are already gasping in horror to the
extent of my liberalism. Nine, for them, is already way too much.
It’s not just about the quantity of colors, though, it is also about
how to choose and use them. How many colors would you say I
used for the nodes in Figure 49.10(a)? If you guessed 16 – which is
the correct answer – you’re very lucky, or you have some Truman

<!-- p.720 -->
720
the atlas for the aspiring network scientist
(a)
(b)
Figure 49.10: (a) The comic
book social network using com-
munities for the node’s color.
(b) An example of the RGB
color space. The black arrows
indicate equal distance move-
ments in this space, connecting
colors at different human per-
ceptive distances.
Capote levels of pattern recognition. In the network I highlighted
three groups of nodes. These have different colors, believe me or
not. Few – if any – people would be able to tell without scanning
the figure for more than a handful of seconds. Requiring this level of
effort from your viewer means to lose them.
Why does Figure 49.10(a) fail? Because it assumes that RGB is a
perceptive color space. In a perceptive color space, if you move by
a given amount, you get to a color that will be perceived differently.
This is wrong, as Figure 49.10(b) shows: the two black arrows in
it make two movements in the space and show that the same RGB
space distance can connect either two virtually identical colors –
virtually identical for our monkey brains – or two very distinct ones.
Figure 49.11: A version of Fig-
ure 49.10(a) with fewer colors
and based on a more sane color
space than RGB.

<!-- p.721 -->
node visual attributes
721
13 Cynthia A Brewer. Color use guide-
lines for mapping. Visualization in
modern cartography, 1994:123–148, 1994
14 Mark Harrower and Cynthia A
Brewer. Colorbrewer. org: an online tool
for selecting colour schemes for maps.
The Cartographic Journal, 40(1):27–37,
2003
15 http://colorbrewer2.org/
16 Erich Neuwirth and R Color Brewer.
Colorbrewer palettes. R package version,
pages 1–1, 2014
17 Yang Liu and Jeffrey Heer. Some-
where over the rainbow: An empirical
assessment of quantitative colormaps.
In Proceedings of the 2018 CHI Conference
on Human Factors in Computing Systems,
pages 1–12, 2018
If there is one message I wish I could ingrain in you after read-
ing this material is this one: RGB is a terrible terrible terrible color
space for information visualization and nobody should use it for
anything related to data design ever. There is some research back-
ing color palettes that align better with human perception – also
including the case of people with color blindness13. A good resource
you can use is the Color Brewer interactive tool14, which will gen-
erate the palettes for you15. Color Brewer is embedded in many
software/programming packages that you might already use for
your visualizations, including R16, Cytoscape (since version 3.7.1,
for earlier version you need the Color Cast plugin), QGis, Python
(Matplotlib and Seaborn, for instance), and Matlab.
Figure 49.11 uses the Color Brewer space and fixes one of the
many problems of Figure 49.10(a). In Figure 49.11 we use also fewer
colors – just nine – which is always good.
Color Brewer and RGB are not the only possible color spaces you
could use. If you are creating visualization for printing, you should
use a CMYK color space. This is similar to RGB, but RGB is an
additive color space, while CMYK is subtractive. Additive color spaces
describe how different wavelengths of light add to each other, which
is how computer screens work. Subtractive color spaces, instead,
describe how ink combines on the page, which is why it’ll show
better how things will look in print. HSV and HSL are alternative
color spaces which transform RGB to be more perceptually-relevant:
we as humans don’t really perceive colors as combinations of red-
blue-green, but as variation in hue, saturation and lightness, which is
what HSL stands for.
Figure 49.12: Some linear color
palettes you’ll find available
in different software. From
top to bottom: viridis (Mat-
plotlib), Gnuplot default, and
jet (Matlab).
There are other options for linear color gradients – which I show
in Figure 49.12. Some of these palettes were systematically compared
across a series of tasks viewer might want to perform17, as well as
different issues your readers might have with perceiving colors.
For instance, to tackle the aforementioned issue of color blindness,
you could transform these palettes into their correspondent black
and white version and see how they look like to a person unable to
distinguish colors but only relying on lightness. I do exactly this in
Figure 49.13 and show that, for instance, the jet palette in Matlab
performs poorly because the two ends of the spectrum become
indistinguishable. Of course, testing for color blindness and other
human vision deficiencies is much more complex than this, and you

<!-- p.722 -->
722
the atlas for the aspiring network scientist
Figure 49.13: The linear color
palettes from Figure 49.12,
transformed in a grayscale.
From top to bottom: viridis
(Matplotlib), Gnuplot default,
and jet (Matlab).
should delve deeper in the literature I cited at the beginning of the
chapter.
Note that here I used node colors for communities. It seems that
I’m suggesting that you shouldn’t find more than nine communities
in your networks. That is not exactly what I’m saying. Of course,
when it comes to the analysis, you will find the number of communi-
ties that you will find. The sky is the limit there. It’s when it comes to
visualizing them that you should never show more than nine. If you
try to break that limit, you may as well not visualize anything. A fa-
mous motto in data visualization is: “emphasizing everything means
to emphasize nothing”. So you need to find a different solution,
maybe showing smaller extracts of your data.
As with node sizes, also in node colors – if you’re applying a
gradient – you’re best served using a (quasi)logarithmic scale to high-
light differences better and make color variance more meaningful.
49.3
Other Features
To wrap up this chapter, let’s see a few more things you can do
to your nodes. They both stem from the same idea: your nodes
represent something, and so you want to communicate this to your
viewers.
The first strategy involves node labels. If you want the audience to
know something, you simply tell them. You plaster some text on top
of your nodes and you call it a day. In my opinion, this is a desperate
move and it should be avoided if possible. Just as in movies, also
in data visualizations it’s better to “show, not tell”. In other words,
nobody wants to read your network. They want it to speak to them.
That is not to say that sometimes a good choice of node labels
can enhance your visualization. You can practically transform your
network into a glorified word cloud. I don’t love it, but I grudgingly
admit that sometimes it works. An example could be the one in Fig-
ure 49.14 – although in this case one should choose a less saturated
color for the nodes, because the current red goes in the way of the
readability of the label. My rule of the thumb is that the node label
font size should have a one-to-one correspondence to the node size. It
would look weird to have a gigantic label on top of a tiny node, and
vice versa.
The second visual attribute you could play with is the node’s
