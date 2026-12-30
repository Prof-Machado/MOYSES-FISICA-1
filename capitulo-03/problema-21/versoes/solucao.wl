(* Problema 3.21 -- Quando Os Ponteiros Coincidem *)

(* Primeiro encontro apos as 9 h *)
t = 270/5.5;
minutos = Floor[t];
segundos = 60 (t - minutos);
Print["9 h ", minutos, " min ", NumberForm[N[segundos], {3, 1}], " s"];

(* Tres ponteiros alinhados (segundo coincide com o minuto) *)
Do[
  tk = 43200 k/11;
  dif = Mod[6 tk - 0.1 tk, 360];
  dif = Min[dif, 360 - dif];
  Print["k=", k, ": ", NumberForm[tk/3600, {4, 3}],
    " h apos 12 h, ponteiro dos segundos a ", NumberForm[dif, {4, 1}],
    " graus do minuto"],
  {k, 1, 11}
]
