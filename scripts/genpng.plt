reset

#remove_border
set lmargin screen 0
set rmargin screen 1
set tmargin screen 0
set bmargin screen 1

se te png size 640,640 enh

se si sq
se pm3d map
unset border
unset xtics
unset ytics
unset colorbox

list = system('ls prof.*')
i = 1
do for [file in list] {
name = sprintf ('mic%03d.png', i)
set out name
sp file u 1:2:4 not
set out
i = i + 1
}

