%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.16
%% Alfa Espalhada Por Neutron

%% Dados
u = 1.0; V = 0.8 * u; w = 0.2 * u;   % V: velocidade do CM; w: velocidade da particula alfa no CM

%% Calculo
th = asin(w / V);              % angulo maximo de deflexao da particula alfa, no lab
va = sqrt(V^2 - w^2);

pa = 4 * va * [cos(th), sin(th)];     % momento da alfa (massa 4) no CM
pn = [4 * u, 0] - pa;                 % momento do neutron (massa 1) no CM

f = 1 - va^2 / u^2;                   % fracao da energia cinetica transferida ao neutron
f_check = (0.5 * dot(pn, pn)) / (0.5 * 4 * u^2);
phi = atan2d(pn(2), pn(1));

%% Resultado
fprintf('theta max = %.2f graus\n', rad2deg(th));
fprintf('fracao para o neutron = %.3f (= %.3f)\n', f, f_check);
fprintf('phi = %.1f graus\n', phi);
