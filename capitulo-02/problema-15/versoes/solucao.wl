(* Problema 2.15 - O Vaso que Cai do Edificio *)

(* Dados *)
g = 9.8;

(* Velocidade no 3o andar (janela de 20 m em 0,5 s) *)
v1 = (20 - 0.5*g*0.5^2)/0.5;

(* (a) altura do edificio *)
H = 20 + v1^2/(2*g);

(* (b) velocidade ao atingir o solo *)
v = v1 + g*0.5;

(* Resultado *)
Print["v no 3 andar = ", NumberForm[N[v1], {6, 2}], " m/s"];
Print["(a) H = ", NumberForm[N[H], {6, 1}], " m"];
Print["(b) v = ", NumberForm[N[v], {6, 1}], " m/s = ", NumberForm[N[v*3.6], {6, 0}], " km/h"];
