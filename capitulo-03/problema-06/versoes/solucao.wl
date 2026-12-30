(* Dados *)
d = {100.0, -100.0, 100.0};

(* Cálculo *)
modulo = Norm[d];
elevacao = ArcTan[Norm[{d[[1]], d[[2]]}], d[[3]]] * 180/Pi;

(* Resultado *)
Print["(a) |d| = ", N[modulo, 4], " m"];
Print["(b) elevacao = ", N[elevacao, 3], " graus"];
Print["(c) projecao (100, -100): sudeste"];
