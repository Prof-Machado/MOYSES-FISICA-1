(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.4 · Os Patinadores Que Dão As Mãos *)

(* Dados *)
m = 60.0; v = 5.0; d = 1.4;
r1 = {0, d/2, 0}; r2 = {0, -d/2, 0};
p1 = m {v, 0, 0}; p2 = m {-v, 0, 0};
origens = {{0, 0, 0}, {3.0, -2.0, 0}};

(* Momento angular total (independente do polo escolhido) *)
Do[
  l = Cross[r1 - o, p1] + Cross[r2 - o, p2];
  Print["L em relação a ", o, " = ", l],
  {o, origens}
]

(* Momento de inércia e velocidade angular após se segurarem (patinação em par) *)
i = 2 m (d/2)^2;
omega = 420/i;

(* Resultado *)
Print["I = ", N[i, 3], "; omega = ", N[omega, 3], " rad/s"];
Print["(a) L = 2 m v (d/2) = 420 kg m^2/s, perpendicular à pista"];
Print["(b) omega = L / (2 m (d/2)^2) = 7.1 rad/s"];
