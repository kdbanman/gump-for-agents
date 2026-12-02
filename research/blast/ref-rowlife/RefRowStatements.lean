/- ref-rowlife: the headline statements as elaborated (numeral types and coercions shown), to check that every
`L / 4` is real division, every log argument is what the paper says, and the quantifiers are in the stated order. -/
import GumpMath.RowLifeSharp
import GumpMath.RowLifeKagomeQSD
import GumpMath.RowLifeCert
import GumpMath.RowLifeCor
import GumpMath.RowLifeUnique
import GumpMath.RowLifeKagomeUnique
import GumpMath.RowLifeET
import GumpMath.RowLifeOSP
set_option pp.numericTypes true
set_option pp.coercions.types true
set_option pp.proofs false
open Gump Gump.RowLife
#check @RowLife.line_peierls2
#check @RowLife.lntau_paper
#check @RowLife.lntau_simple
#check @RowLife.lntau_rate
#check @RowLife.ET_full_ge
#check @RowLife.lntau_wide
#check @RowLife.line_qsd_unique
#check @Row.row_peierls2
#check @Row.lntau_row
#check @OSP.osp_cor7
