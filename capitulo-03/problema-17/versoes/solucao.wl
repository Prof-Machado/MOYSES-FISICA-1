(* Problema 3.17 -- Pedra Que Cai Do Balao *)

(* Dados *)
g = 9.8; t = 3.0; ang = 30 Degree;

(* Calculo *)
vy = g t;
vx = vy Tan[ang];
altura = g t^2/2;
distanciaHorizontal = vx t;
velocidadeSolo = vy/Cos[ang];

(* Resultado *)
Print["(a) velocidade do balao  = ", NumberForm[vx, {4, 2}], " m/s = ",
  NumberForm[vx*3.6, {3, 1}], " km/h"];
Print["(b) altura               = ", NumberForm[altura, {3, 1}], " m"];
Print["(c) distancia horizontal = ", NumberForm[distanciaHorizontal, {3, 1}], " m"];
Print["(d) velocidade no solo   = ", NumberForm[velocidadeSolo, {3, 1}], " m/s"];
