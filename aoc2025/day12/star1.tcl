proc f {} {
    fconfigure stdin -translation lf -encoding iso8859-1 -buffersize 1048576
    set data [read stdin]
    set cut [string last \n $data [string first x $data]]
    set flat [string map {x " " : " "} [string range $data [incr cut] end]]
    set n 0
    foreach {w l c0 c1 c2 c3 c4 c5} $flat {
        incr n [expr {($w / 3) * ($l / 3) >= $c0 + $c1 + $c2 + $c3 + $c4 + $c5}]
    }
    puts $n
}
f
