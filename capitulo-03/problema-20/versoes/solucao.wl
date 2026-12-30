(* Problema 3.20 -- A Ultracentrifuga *)

(* Dados *)
g = 9.8; rpm = 50000; r = 0.20;

(* Calculo *)
w = rpm 2 Pi/60;
a = w^2 r;

(* Resultado *)
Print["omega = ", NumberForm[w, 4], " rad/s"];
Print["a = ", ScientificForm[a, 3], " m/s^2"];
Print["a/g = ", ScientificForm[a/g, 2]];
