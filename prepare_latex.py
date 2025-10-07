import numpy as np

from os import walk

mypath = "C:/Users/cguen/Pictures/MTG/Otter"

filenames = next(walk(mypath), (None, None, []))[2]  # [] if no file

print(filenames)
height = 8.8

with open("latex_otter.txt", "w") as f:
    f.write("\\documentclass{article}\n\\usepackage[margin=15mm, landscape]{geometry}\n\\usepackage{graphicx}\n\\usepackage{tikz}\n\\pagestyle{empty}\n\\begin{document}\n\\noindent")
    for i in range(len(filenames)):
        f.write("\n")
        f.write("\\includegraphics[height="+str(height)+"cm, keepaspectratio=true]{cards/" + filenames[i] +"}%")
        if (i + 1) % 4 == 0:
            f.write("\\\\ \n\n\\noindent")
            # f.write("\\\\ \n\\vspace{-\parskip}\\vspace{-\\baselineskip}\par%\n\\noindent")
        if (i + 1) % 8 == 0:
            f.write("\n\\begin{tikzpicture}[remember picture,overlay]\,\\def\\ncols{4}\n\\def\\nrows{2}\n\\def\\pagewidth{29.7cm}\n\\def\\pageheight{21cm}\n\\def\\imgwidth{\\pagewidth/\\ncols}\n\\def\\imgheight{\\pageheight/\\nrows}\n\\foreach \\c in {0,...,5} {\n\\draw[black, thin] (\\c*6.32cm,0) -- (\\c*6.32cm,\\pageheight-2.5cm);}\\foreach \\r in {1} {\n\\draw[black, thin] (-1cm,\\r*8.8cm+0.45cm) -- (\\pagewidth-3.5cm,\\r*8.8cm+0.45cm);}\n\\end{tikzpicture}\n")
            f.write("\n\\newpage\n\\noindent")
    f.write("\n\\end{document}")