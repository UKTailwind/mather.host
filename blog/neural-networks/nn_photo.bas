' nn_photo.bas - what does the network see? A JPEG shown on the screen with MobileNet's five best guesses.
'
' MobileNet v1 (0.25, 128 x 128) knows 1,000 kinds of object. NN RUN PICTURE decodes the file, scales it to
' 128 x 128 and runs the network; the five largest outputs are its five best guesses, named from mbnet128.txt.
' RUN "nn_photo", file$ [, SHOT]   (a JPEG about 224 pixels square, the file's name not in quotes; SHOT saves the
' screen as A:/nn/nn_photo.png). Needs the NN command (8.00.00RC3) and the nn folder in A:/nn.
Option Explicit
Option Base 0
Dim integer w, h, c, n, i, k, best(4), x0, y0, bw
Dim f$, t, p(4), shot
Dim out(999), tmp(999)
Dim lab$(999)                            ' ImageNet's names, a line each

f$ = Field$(MM.CmdLine$, 1, ",")
If f$ = "" Then Print "Give it a photograph: RUN " + Chr$(34) + "nn_photo" + Chr$(34) + ", A:/photos/cat.jpg" : End
shot = UCase$(Field$(MM.CmdLine$, 2, ",")) = "SHOT"
NN OPEN "A:/nn/models/mbnet128.tmdl"
NN INFO w, h, c, n
Open "A:/nn/models/mbnet128.txt" For Input As #1
For i = 0 To n - 1 : Line Input #1, lab$(i) : Next
Close #1

t = Timer
NN RUN PICTURE f$, out()
t = Timer - t

' the five largest outputs
Math Scale out(), 1, tmp()
For k = 0 To 4
  p(k) = Math(Max tmp(), i)
  best(k) = i : tmp(i) = -1
Next

Mode 1, 16
CLS
Text 20, 14, "What does the network see?", "LT", 1, 2, RGB(WHITE)
Load Jpg f$, 20, 60
x0 = 280 : y0 = 70 : bw = MM.HRES - x0 - 40
Text x0, y0 - 6, "MobileNet's five best guesses", "LB", 1, 1, RGB(GRAY)
For k = 0 To 4
  Text x0, y0 + k * 44 + 4, Left$(lab$(best(k)), 56), "LT", 1, 1, Choice(k = 0, RGB(GREEN), RGB(WHITE))
  Box x0, y0 + k * 44 + 20, bw, 14, 1, RGB(GRAY), RGB(BLACK)
  Box x0, y0 + k * 44 + 20, Max(2, p(k) * bw), 14, 1, Choice(k = 0, RGB(GREEN), RGB(CERULEAN)), Choice(k = 0, RGB(GREEN), RGB(CERULEAN))
  Text x0 + bw + 6, y0 + k * 44 + 20, Str$(Int(p(k) * 100 + 0.5)) + "%"
Next
Text 20, 300, "NN RUN PICTURE: decoded, scaled to 128 x 128 and run in " + Str$(Int(t)) + " ms", "LT", 1, 1, RGB(GRAY)
NN TIME t
Text 20, 316, "The network alone: " + Str$(t, 0, 1) + " ms on a Colour Maximite 2", "LT", 1, 1, RGB(GRAY)
NN CLOSE
If shot Then Save Png "A:/nn/nn_photo.png", 0, 0, MM.HRES, 340
