(* Problema 5.6 -- Duas Molas e um Peso *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
l0 = 0.5; (* comprimento horizontal original das molas (m) *)
d = 0.15; (* deslocamento vertical do peso (m) *)
mg = 9.8; (* peso pendurado (N) *)

(* Calculo *)
l = N[Sqrt[l0^2 + d^2]]; (* comprimento esticado de cada mola *)
dl = l - l0; (* deformacao *)
senAlfa = d/l; (* seno do angulo com a horizontal *)

(* Equilibrio vertical: mg = 2 k dL sen(alfa) *)
k = mg/(2*dl*senAlfa);

(* Resultado *)
Print["L = ", NumberForm[l, {5, 4}], " m, dL = ", NumberForm[dl, {5, 4}],
      " m, sen = ", NumberForm[senAlfa, {4, 4}], ", k = ", NumberForm[k, {4, 0}], " N/m"];
