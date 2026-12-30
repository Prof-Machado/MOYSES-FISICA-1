(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.11 *)
(* Caminhao Contra Carro No Cruzamento *)

(* Dados *)
m1 = 1000; v1 = 90/3.6;   (* carro: 1 t a 90 km/h, eixo leste *)
m2 = 3000; v2 = 60/3.6;   (* caminhao: 3 t a 60 km/h, eixo norte *)
mu = 1/2; g = 9.8;

(* Calculo *)
px = m1 v1;
py = m2 v2;

theta = ArcTan[px, py] 180/Pi;        (* angulo da velocidade final, N de E *)
V = Sqrt[px^2 + py^2]/(m1 + m2);      (* velocidade do conjunto apos a colisao *)
d = V^2/(2 mu g);                     (* distancia ate parar (atrito) *)

(* Resultado *)
Print["theta = ", N[theta, 3], " graus ao N de E"];
Print["V = ", N[V, 3], " m/s"];
Print["d = ", N[d, 3], " m"];
