(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.8 · A Bala Que Atravessa O Pêndulo *)

(* Dados *)
m = 0.005; M = 2.0; vi = 400.0; vf = 100.0; g = 9.8;

(* Cálculo *)
V = m*(vi - vf)/M;
h = V^2/(2*g);
tTravessia = 0.03/((vi + vf)/2);

(* Resultado *)
Print["V = ", NumberForm[V, {10, 3}], " m/s; h = ", NumberForm[100*h, {10, 2}],
  " cm; travessia de 3 cm ~ ", ScientificForm[tTravessia, 1], " s"];
Print["V = m(vi - vf)/M = 0,75 m/s"];
Print["h = V^2/2g = 2,9 cm"];
