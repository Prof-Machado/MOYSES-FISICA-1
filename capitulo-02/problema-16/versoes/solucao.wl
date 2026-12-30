(* Problema 2.16 - O Foguete Meteorologico *)

(* Dados *)
g = 9.8;
a = 1.5*g;
tq = 30.0;

(* Fim da queima *)
v1 = a*tq;
h1 = a*tq^2/2;

(* (a) altitude maxima (apos desligar o motor, subida livre) *)
H = h1 + v1^2/(2*g);

(* (b) velocidade no solo e tempo total ate o impacto *)
v = Sqrt[2*g*H];
t = tq + v1/g + Sqrt[2*H/g];

(* Resultado *)
Print["fim da queima: v1 = ", NumberForm[N[v1], {6, 0}], " m/s, h1 = ", NumberForm[N[h1], {6, 0}], " m"];
Print["(a) h max = ", NumberForm[N[H], {6, 0}], " m"];
Print["(b) v = ", NumberForm[N[v], {6, 0}], " m/s = ", NumberForm[N[v*3.6], {6, 0}], " km/h, t = ", NumberForm[N[t], {6, 0}], " s"];
