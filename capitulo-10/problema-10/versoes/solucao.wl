(* Problema 10.10 - Duas Massas que se Atraem *)

(* Dados *)
G = 1.0; m1 = 2.0; m2 = 5.0; r0 = 10.0;
dt = 10^-5;

(* Integração numérica (Euler) até separação r = 4 *)
{x1, x2, v1, v2} = {0.0, r0, 0.0, 0.0};
While[x2 - x1 > 4.0,
  a = G/(x2 - x1)^2;
  v1 += m2*a*dt;
  v2 -= m1*a*dt;
  x1 += v1*dt;
  x2 += v2*dt;
];
r = x2 - x1;
k = Sqrt[2*G/(m1 + m2)*(1/r - 1/r0)];

(* Resultado *)
Print["r = ", N[r, 5], ": v1 = ", N[v1, 5], " (fórmula ", N[m2*k, 5], ")"];
Print["v2 = ", N[-v2, 5], " (fórmula ", N[m1*k, 5], ")"];
