(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.19 *)
(* Bolinha Presa A Dois Fios *)

(* Dados *)
m = 1.0; g = 9.8; l = 1.0;

(* Tensões em função de omega *)
t1[w_] := m*g/2 + 3*m*w^2*l/8;
t2[w_] := Sqrt[3]*m/8*(w^2*l - 4*g);

(* acima disso o fio inferior fica frouxo (T2 = 0) *)
omegaCritico = 2*Sqrt[g/l];

(* Conferência por sistema linear em omega = 7 rad/s *)
w0 = 7;
sol = Solve[{0.5 t1c - (Sqrt[3]/2) t2c == m*g,
             (Sqrt[3]/2) t1c + 0.5 t2c == m*w0^2*Sqrt[3]*l/4},
            {t1c, t2c}][[1]];

(* Resultado *)
Print["omega crítico = ", N[omegaCritico, 4], " rad/s (l = 1 m)"];
Print["conferência em omega = ", w0, ": T1 = ", N[t1c /. sol, 5],
      " N, T2 = ", N[t2c /. sol, 5], " N"];
