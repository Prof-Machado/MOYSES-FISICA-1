(* Problema 2.5 - Graficos do Velocimetro *)

(* Dados (velocimetro por trechos) *)
tp = {0, 0.5, 2, 2.5, 3, 3.5, 4.5, 5};
vp = {0, 45, 45, 0, 0, 75, 75, 0};

vInterp = Interpolation[Transpose[{tp, vp}], InterpolationOrder -> 1];

(* Aceleracao media em janelas *)
media[t1_, t2_] := (vInterp[t2] - vInterp[t1])/3.6/((t2 - t1)*60);

(* Espaco total por integracao trapezoidal nos pontos originais *)
dx = Table[(vp[[i]] + vp[[i + 1]])/2*(tp[[i + 1]] - tp[[i]])/60, {i, Length[tp] - 1}];
espacoTotal = Total[dx];

(* Resultado *)
Print["a media 0-1 min = ", NumberForm[N[media[0, 1]], {3, 3}], " m/s^2"];
Print["a media 2-3 min = ", NumberForm[N[media[2, 3]], {3, 3}], " m/s^2"];
Print["espaco total = ", NumberForm[N[espacoTotal], {3, 3}], " km"];
