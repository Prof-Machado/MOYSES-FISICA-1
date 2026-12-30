(* Problema 12.14 - A Roda Que Sobe A Rampa *)

(* Dados *)
g = 9.8; R = 0.3; v = 4.0;

(* Cálculo: conservação de energia, (3/4) M v^2 = M g (h - R) *)
h = R + 3 v^2/(4 g);

(* Resultado *)
Print["h = ", N[h, 4], " m (o centro sobe ", N[h - R, 4], " m)"];
