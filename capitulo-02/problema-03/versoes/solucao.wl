(* Problema 2.3 - Velocidade Media em Tres Trechos *)

(* Dados *)
d = {10, 10, 10};
v = {40, 80, 30};

(* Calculo *)
t = d/v;
vm = Total[d]/Total[t];
mediaAritmetica = Mean[v];

(* Resultado *)
Print["tempos (h) = ", NumberForm[N[t], {3, 3}], ", total = ", NumberForm[N[Total[t]], {3, 3}], " h"];
Print["velocidade media = ", NumberForm[N[vm], {3, 1}], " km/h; media aritmetica = ", NumberForm[N[mediaAritmetica], {3, 0}], " km/h"];
