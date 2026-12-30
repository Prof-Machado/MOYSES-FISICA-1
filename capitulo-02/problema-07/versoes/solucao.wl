(* Problema 2.7 - Distancia de Parada *)

(* Dados *)
tr = 0.7;
a = 6.0;
L = 4.0;
vKmh = {30, 60, 90};

(* Calculo *)
v = vKmh/3.6;
d1 = v*tr;
d2 = v^2/(2*a);
dTotal = d1 + d2;
carros = dTotal/L;

(* Resultado *)
Print["v        reacao      frenagem    d total     carros"];
Do[
  Print[vKmh[[k]], " km/h  ", NumberForm[N[d1[[k]]], {5, 1}], " m   ",
        NumberForm[N[d2[[k]]], {5, 1}], " m   ",
        NumberForm[N[dTotal[[k]]], {5, 1}], " m   ",
        NumberForm[N[carros[[k]]], {4, 1}]],
  {k, 1, Length[vKmh]}
];
