# Debugging
You cannot change how the game loads a .modinfo file once you have launched the game.  You can however, change the contents of the files it references, like editing an SQL file. This is useful for debugging faster, and saving time relaunching the game.

# Art
## SVG Icons
It can be useful to adapt existing art or references into the civ style. This does often require some transformations.
One of these that I have personally found useful, is converting an image into a vector format, which allows for simplification
which can be useful for making icons more clear at small resolution. 

My current workflow for this is: 
Use [Vtracer](https://www.visioncortex.org/vtracer/) on my image, using Color and adjusting the Filter Speckle and Color Precision
until I have a nice balance between simplicity and clarity. If you are losing clarity on certain parts but there are others that need
that level, you can also just output multiple images and overlay them in your image editor of choice, erasing that parts that didnt look good.

Once you are happy, you can download the SVG equivalent, and then paste it into your image editor, and then its back to being a raster layer.

If you want an AI-free approach, the paid online tool VectorMagic does a similar thing.

If you are doing this for a mono-color icon, like say, a unit flag, you can just do B/W. For that i would assume it would be best at just
simplifying your curves and making them nice and clean (i draw very wobbly lines so its good at correcting it).
## Outlines
Oftentimes when you take existing art from the internet or pictures or whatever, you will have problems at the image borders. 
Image editors have gotten very good at pulling subjects out of an image (or even AI based segmentation approaches), but they do often
have issues with bleed in or aliasing, where the monitor or image interpolates the subjects edges with the background its behind. 
So for example, pulling out an image of a guy in a green screen, there will be a noticeable green hue around him.
If you are a VFX whiz, you would do Chroma Keying, but I frankly, am not. And neither are Firaxis, so they tend to use outlines.
In short, you make a black border around your image, which adds a slightly cartoonish look, but can be quite stylish. I will detail how
to do this in GIMP, but Photoshop will have something similar:
- Select all pixels that are not fully transparent of your image, with Layer>Transparency>Alpha to Selection
- Selection>Grow, choosing 1 pixel
- Copy and Paste this selection to a new layer
- Select this new layer, placing it above your original image layer.
- Choose the Fill Tool, and choose full Black as a colour and fill in your selection. It will look all black now in the renderer, but we will sort it
- Now Selection>Shrink, choosing 2 pixels
- Cut that selection. You should be left with a thick black outline around your image of 2 pixels.

You can also vary the grow/shrink size to what suits the image. it will vary based on the image size, 2 pixels is a lot for 64x64, but not much for 1024x1024.
This approach also increases the size of the image by 1 pixel too, by the Grow. Its also valid to do only Shrink to prevent this, but in doing so
you are then sacrificing the edges of the original image content.

## Mementos
You basically need to do Color Curves, but its a pain.
