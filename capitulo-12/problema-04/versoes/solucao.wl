(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.4 *)
(* Cubo em Torno de um Diâmetro (eixo que passa pelo centro, paralelo a uma aresta) *)

(* Integração analítica sobre o cubo de aresta a = 1, centrado na origem *)
ITeorico = Integrate[x^2 + y^2, {x, -1/2, 1/2}, {y, -1/2, 1/2}, {z, -1/2, 1/2}];

(* Resultado *)
Print["I/(M a^2) = ", N[ITeorico, 5], "; 1/6 = ", N[1/6, 5]];
Print["I = (1/12) M (a^2 + a^2) = (1/6) M a^2"];
