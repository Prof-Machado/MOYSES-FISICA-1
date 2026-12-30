%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.14 · O 3º Estágio do Saturno V

%% Dados
dm = 105000 / 475;
F = 90000 * 9.8;
M0 = 138000;
Mf = 33000;

%% Cálculo
ve = F / dm;
dv = ve * log(M0 / Mf);

%% Resultado
fprintf('dm/dt = %.1f kg/s\n', dm);
fprintf('(a) ve = %.0f m/s = %.2fe3 m/s\n', ve, ve/1000);
fprintf('(b) dv = %.0f m/s = %.2f km/s = %.0f km/h\n', dv, dv/1000, dv*3.6);
