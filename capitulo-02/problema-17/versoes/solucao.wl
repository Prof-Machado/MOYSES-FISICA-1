(* Problema 2.17 - Grafico V x T da Fig. 2.19 *)

(* Dados (pontos do grafico v(t)) *)
tp = {0, 8, 12, 16};
vp = {0, 12, -12, -12};

(* Interpolacao linear e integral *)
vInterp = Interpolation[Transpose[{tp, vp}], InterpolationOrder -> 1];
x[tf_] := NIntegrate[vInterp[u], {u, 0, tf}];
espacoPercorrido = NIntegrate[Abs[vInterp[u]], {u, 0, 12}];

(* Resultado *)
Print["(b) percorrido ate 12 s = ", NumberForm[espacoPercorrido, {6, 1}], " m"];
Print["(c) x(12) = ", NumberForm[x[12], {6, 1}], " m"];
