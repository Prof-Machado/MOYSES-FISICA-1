(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.16 *)
(* A Centrífuga Do Parque *)

(* Dados *)
g = 9.8; mu = 0.5; R = 2;

(* Cálculo *)
(* atrito estático sustenta o peso: mu m omega^2 R = m g *)
omega = Sqrt[g/(mu*R)];
rpm = omega*60/(2*Pi);

(* Resultado *)
Print["omega = ", N[omega, 4], " rad/s"];
Print["      = ", N[rpm, 3], " rpm"];
