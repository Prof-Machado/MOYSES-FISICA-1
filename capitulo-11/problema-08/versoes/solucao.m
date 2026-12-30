%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.8 · A 3ª Lei De Kepler E Mercúrio

%% Dados
G  = 6.67e-11;
Ms = 1.99e30;
rp = 4.59e10;   % perélio
ra = 6.97e10;   % afélio

%% Cálculo
a = (rp + ra) / 2;
T = 2 * pi * sqrt(a^3 / (G * Ms));

%% Resultado
fprintf('a = %.3e m; T = %.3e s = %.1f dias\n', a, T, T/86400);

fprintf('(a) l = 2mA/T    (b) T^2/a^3 = 4*pi^2/(G*Ms)\n');
fprintf('(c) T = 2*pi*sqrt(a^3/(G*Ms)) = %.2e s = %.0f dias\n', T, T/86400);
