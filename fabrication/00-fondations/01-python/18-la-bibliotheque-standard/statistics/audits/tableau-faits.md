# Tableau des faits — statistics

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le module appartient à la **bibliothèque standard** (*standard library*). | `python-doc-statistics` | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 20% |
| | |  | f10 | The mode is unique in that it is the only statistic in this package that also applies to nominal (non-numeric) data: | 20% |
| 2 | Le module calcule des indicateurs mathématiques sur des données numériques réelles. | `python-doc-statistics` | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 71% |
| | |  | f10 | The mode is unique in that it is the only statistic in this package that also applies to nominal (non-numeric) data: | 43% |
| 3 | Sauf mention contraire, ses fonctions acceptent les entiers ( ) et les flottants ( ). | `python-doc-statistics` | f2 | Unless explicitly noted, these functions support int, float, Decimal and Fraction. | 71% |
| | |  | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 14% |
| 4 | Elles gèrent aussi les types et . | `python-doc-statistics` | f2 | Unless explicitly noted, these functions support int, float, Decimal and Fraction. | 33% |
| | |  | f10 | The mode is unique in that it is the only statistic in this package that also applies to nominal (non-numeric) data: | 33% |
| 5 | Tu peux passer une liste, un tuple ou tout itérable (objet parcourable élément par élément), sans trier avant. | `python-doc-statistics` | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 9% |
| | |  | f11 | Return a list of the most frequently occurring values in the order they were first encountered in the data. Will return more than one result if there are multiple modes or an empty list if the data is empty: | 9% |
| 6 | Évite de mélanger des types différents dans une même liste, car le résultat devient imprévisible. | `python-doc-statistics` | f2 | Unless explicitly noted, these functions support int, float, Decimal and Fraction. | 10% |
| | |  | f11 | Return a list of the most frequently occurring values in the order they were first encountered in the data. Will return more than one result if there are multiple modes or an empty list if the data is empty: | 10% |
| 7 | Retire ces (par exemple avec ), car ils faussent les fonctions qui trient ou comptent en interne. | `python-doc-statistics` | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 12% |
| | |  | f2 | Unless explicitly noted, these functions support int, float, Decimal and Fraction. | 12% |
| 8 | La fonction calcule la moyenne arithmétique d'une série. | `python-doc-statistics` | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 67% |
| | |  | f29 | This function does not attempt to verify that you have passed the actual mean as xbar. | 33% |
| 9 | Elle additionne toutes les valeurs puis divise ce total par le nombre d'éléments. | `python-doc-statistics` | f7 | When the number of data points is even, the median is interpolated by taking the average of the two middle values: | 25% |
| | |  | f11 | Return a list of the most frequently occurring values in the order they were first encountered in the data. Will return more than one result if there are multiple modes or an empty list if the data is empty: | 25% |
| 10 | Cet indicateur reste très sensible aux valeurs extrêmes. | `python-doc-statistics` | f6 | The median is a robust measure of central location and is less affected by the presence of outliers. | 43% |
| | |  | f5 | The mean is strongly affected by outliers and is not necessarily a typical example of the data points. | 29% |
| 11 | Pour obtenir une valeur typique malgré des écarts extrêmes, utilise la **médiane** (*median*). | `python-doc-statistics` | f5 | The mean is strongly affected by outliers and is not necessarily a typical example of the data points. | 33% |
| | |  | f6 | The median is a robust measure of central location and is less affected by the presence of outliers. | 33% |
| 12 | Elle représente le centre d'une série triée. | `python-doc-statistics` | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 20% |
| | |  | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 0% |
| 13 | Pour un effectif impair, renvoie exactement l'élément central. | `python-doc-statistics` | f7 | When the number of data points is even, the median is interpolated by taking the average of the two middle values: | 33% |
| | |  | f25 | When the number of data points is odd, the middle data point is returned: | 33% |
| 14 | Pour un effectif pair, elle renvoie la moyenne des deux valeurs du milieu. | `python-doc-statistics` | f7 | When the number of data points is even, the median is interpolated by taking the average of the two middle values: | 86% |
| | |  | f25 | When the number of data points is odd, the middle data point is returned: | 43% |
| 15 | Les fonctions et calculent le mode sur des valeurs distinctes ou des catégories nominales, comme du texte. | `python-doc-statistics` | f8 | Return the single most common data point from discrete or nominal data. | 22% |
| | |  | f10 | The mode is unique in that it is the only statistic in this package that also applies to nominal (non-numeric) data: | 22% |
| 16 | Ce sont les fonctions du module adaptées aux données non numériques sans ordre naturel. | `python-doc-statistics` | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 50% |
| | |  | f10 | The mode is unique in that it is the only statistic in this package that also applies to nominal (non-numeric) data: | 50% |
| 17 | Les éléments doivent toutefois rester hachables, car Python compte leurs occurrences en interne. | `python-doc-statistics` | f10 | The mode is unique in that it is the only statistic in this package that also applies to nominal (non-numeric) data: | 9% |
| | |  | f18 | Raises StatisticsError if there is not at least one data point. | 9% |
| 18 | Convertis d'abord chaque sous-liste en tuple si ce cas se présente. | `python-doc-statistics` | f9 | If there are multiple modes with the same frequency, returns the first one encountered in the data. | 12% |
| | |  | f11 | Return a list of the most frequently occurring values in the order they were first encountered in the data. Will return more than one result if there are multiple modes or an empty list if the data is empty: | 12% |
| 19 | Depuis Python 3.8, renvoie la première valeur rencontrée dans la liste. | `python-doc-statistics` | f11 | Return a list of the most frequently occurring values in the order they were first encountered in the data. Will return more than one result if there are multiple modes or an empty list if the data is empty: | 43% |
| | |  | f7 | When the number of data points is even, the median is interpolated by taking the average of the two middle values: | 29% |
| 20 | Pour obtenir tous les ex aequo, appelle plutôt . | `python-doc-statistics` | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 0% |
| | |  | f2 | Unless explicitly noted, these functions support int, float, Decimal and Fraction. | 0% |
| 21 | Elle renvoie une liste contenant tous les modes dans leur ordre d'apparition. | `python-doc-statistics` | f11 | Return a list of the most frequently occurring values in the order they were first encountered in the data. Will return more than one result if there are multiple modes or an empty list if the data is empty: | 50% |
| | |  | f9 | If there are multiple modes with the same frequency, returns the first one encountered in the data. | 25% |
| 22 | De plus, sur une liste vide, renvoie sans planter. | `python-doc-statistics` | f11 | Return a list of the most frequently occurring values in the order they were first encountered in the data. Will return more than one result if there are multiple modes or an empty list if the data is empty: | 50% |
| | |  | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 25% |
| 23 | Si tu veux le plus petit ou le plus grand mode, combine ou . | `python-doc-statistics` | f8 | Return the single most common data point from discrete or nominal data. | 20% |
| | |  | f9 | If there are multiple modes with the same frequency, returns the first one encountered in the data. | 20% |
| 24 | Pour mesurer cet éloignement autour de la moyenne, on calcule l'**écart-type** (*standard deviation*). | `python-doc-statistics` | f12 | Return the sample standard deviation (the square root of the sample variance). | 40% |
| | |  | f14 | Return the population standard deviation (the square root of the population variance). | 40% |
| 25 | Plus l'écart-type est petit, plus les valeurs sont regroupées autour de la moyenne. | `python-doc-statistics` | f26 | A large variance indicates that the data is spread out; a small variance indicates it is clustered closely around the mean. | 71% |
| | |  | f5 | The mean is strongly affected by outliers and is not necessarily a typical example of the data points. | 29% |
| 26 | Il fait ensuite la moyenne de ces carrés, ce qui donne la variance. | `python-doc-statistics` | f26 | A large variance indicates that the data is spread out; a small variance indicates it is clustered closely around the mean. | 33% |
| | |  | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 17% |
| 27 | Enfin, il prend la racine carrée pour revenir dans l'unité d'origine, ici en FCFA. | `python-doc-statistics` | f12 | Return the sample standard deviation (the square root of the sample variance). | 22% |
| | |  | f14 | Return the population standard deviation (the square root of the population variance). | 22% |
| 28 | Le module propose deux fonctions proches : et . | `python-doc-statistics` | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 40% |
| | |  | f2 | Unless explicitly noted, these functions support int, float, Decimal and Fraction. | 20% |
| 29 | - Utilise sur un échantillon, par exemple les ventes d'une semaine sur l'année. | `python-doc-statistics` | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 14% |
| | |  | f27 | This is the sample variance s² with Bessel’s correction, also known as variance with N-1 degrees of freedom. | 14% |
| 30 | Python divise la somme des carrés par (correction de Bessel) pour corriger cette sous-estimation. | `python-doc-statistics` | f27 | This is the sample variance s² with Bessel’s correction, also known as variance with N-1 degrees of freedom. | 22% |
| | |  | f18 | Raises StatisticsError if there is not at least one data point. | 11% |
| 31 | Si l'échantillon est représentatif, la variance obtenue devient une estimation sans biais. | `python-doc-statistics` | f12 | Return the sample standard deviation (the square root of the sample variance). | 14% |
| | |  | f13 | Raises StatisticsError if data has fewer than two values. | 14% |
| 32 | - Utilise quand tes données couvrent toute la population, comme tous les livreurs de la boutique. | `python-doc-statistics` | f14 | Return the population standard deviation (the square root of the population variance). | 30% |
| | |  | f20 | Setting the method to “inclusive” is used for describing population data or for samples that are known to include the most extreme values from the population. | 20% |
| 33 | Python divise simplement par . | `python-doc-statistics` | f18 | Raises StatisticsError if there is not at least one data point. | 33% |
| | |  | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 0% |
| 34 | Si tu connais déjà la moyenne de l'échantillon, passe-la via à . | `python-doc-statistics` | f29 | This function does not attempt to verify that you have passed the actual mean as xbar. | 50% |
| | |  | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 17% |
| 35 | Python évite ainsi de la calculer deux fois. | `python-doc-statistics` | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 17% |
| | |  | f7 | When the number of data points is even, the median is interpolated by taking the average of the two middle values: | 17% |
| 36 | Attention toutefois : ne vérifie pas si ton est exact. | `python-doc-statistics` | f29 | This function does not attempt to verify that you have passed the actual mean as xbar. | 25% |
| | |  | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 0% |
| 37 | Comme divise par , elle exige au moins deux valeurs. | `python-doc-statistics` | f13 | Raises StatisticsError if data has fewer than two values. | 50% |
| | |  | f6 | The median is a robust measure of central location and is less affected by the presence of outliers. | 33% |
| 38 | De son côté, accepte toute série non vide, dès un élément. | `python-doc-statistics` | f15 | Return the population variance of data, a non-empty sequence or iterable of real-valued numbers. | 25% |
| | |  | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 12% |
| 39 | La fonction répond à ce besoin. | `python-doc-statistics` | f10 | The mode is unique in that it is the only statistic in this package that also applies to nominal (non-numeric) data: | 33% |
| | |  | f29 | This function does not attempt to verify that you have passed the actual mean as xbar. | 33% |
| 40 | Un **quantile** (*quantile*) est un seuil qui partage une série ordonnée en intervalles de même probabilité. | `python-doc-statistics` | f16 | Divide data into n continuous intervals with equal probability. Returns a list of n - 1 cut points separating the intervals. | 38% |
| | |  | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 0% |
| 41 | La fonction renvoie une liste de points de coupure. | `python-doc-statistics` | f16 | Divide data into n continuous intervals with equal probability. Returns a list of n - 1 cut points separating the intervals. | 60% |
| | |  | f7 | When the number of data points is even, the median is interpolated by taking the average of the two middle values: | 40% |
| 42 | Par défaut, vaut , ce qui donne trois quartiles (25 %, 50 % et 75 %). | `python-doc-statistics` | f17 | Set n to 4 for quartiles (the default). Set n to 10 for deciles. Set n to 100 for percentiles which gives the 99 cuts points that separate data into 100 equal sized groups. Raises StatisticsError if n is not least 1. | 60% |
| | |  | f19 | The default method is “exclusive” and is used for data sampled from a population that can have more extreme values than found in the samples. | 20% |
| 43 | Passe pour les déciles ou pour les centiles. | `python-doc-statistics` | f17 | Set n to 4 for quartiles (the default). Set n to 10 for deciles. Set n to 100 for percentiles which gives the 99 cuts points that separate data into 100 equal sized groups. Raises StatisticsError if n is not least 1. | 67% |
| | |  | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 0% |
| 44 | Pour des seuils pertinents, garde plus de valeurs que de tranches . | `python-doc-statistics` | f5 | The mean is strongly affected by outliers and is not necessarily a typical example of the data points. | 20% |
| | |  | f6 | The median is a robust measure of central location and is less affected by the presence of outliers. | 20% |
| 45 | L'argument nommé adapte le calcul à ton jeu de données : - (par défaut) convient à un échantillon, car la population peut contenir des valeurs plus extrêmes. | `python-doc-statistics` | f19 | The default method is “exclusive” and is used for data sampled from a population that can have more extreme values than found in the samples. | 40% |
| | |  | f20 | Setting the method to “inclusive” is used for describing population data or for samples that are known to include the most extreme values from the population. | 27% |
| 46 | - convient à une population complète ou à un échantillon incluant déjà les extrêmes. | `python-doc-statistics` | f20 | Setting the method to “inclusive” is used for describing population data or for samples that are known to include the most extreme values from the population. | 57% |
| | |  | f19 | The default method is “exclusive” and is used for data sampled from a population that can have more extreme values than found in the samples. | 43% |
| 47 | Quand une coupure tombe entre deux valeurs, Python calcule un seuil proportionnel entre ces deux voisines. | `python-doc-statistics` | f7 | When the number of data points is even, the median is interpolated by taking the average of the two middle values: | 18% |
| | |  | f13 | Raises StatisticsError if data has fewer than two values. | 18% |
| 48 | Par exemple, au tiers entre et , renvoie . | `python-doc-statistics` | f9 | If there are multiple modes with the same frequency, returns the first one encountered in the data. | 50% |
| | |  | f7 | When the number of data points is even, the median is interpolated by taking the average of the two middle values: | 25% |
| 49 | Presque toutes les fonctions ( , , , , ) lèvent alors . | `python-doc-statistics` | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 20% |
| | |  | f2 | Unless explicitly noted, these functions support int, float, Decimal and Fraction. | 20% |
| 50 | Pour , l'erreur survient dès qu'il y a moins de deux valeurs. | `python-doc-statistics` | f13 | Raises StatisticsError if data has fewer than two values. | 43% |
| | |  | f6 | The median is a robust measure of central location and is less affected by the presence of outliers. | 29% |
| 51 | est une sous-classe de propre au module . | `python-doc-statistics` | f21 | Subclass of ValueError for statistics-related exceptions. | 50% |
| | |  | f1 | This module provides functions for calculating mathematical statistics of numeric (Real-valued) data. | 25% |
| 52 | Elle survient aussi si est inférieur à dans . | `python-doc-statistics` | f10 | The mode is unique in that it is the only statistic in this package that also applies to nominal (non-numeric) data: | 33% |
| | |  | f17 | Set n to 4 for quartiles (the default). Set n to 10 for deciles. Set n to 100 for percentiles which gives the 99 cuts points that separate data into 100 equal sized groups. Raises StatisticsError if n is not least 1. | 33% |
| 53 | Depuis Python 3.13, accepte un seul élément, mais échoue toujours sur une liste vide. | `python-doc-statistics` | f18 | Raises StatisticsError if there is not at least one data point. | 20% |
| | |  | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 10% |
| 54 | Sans donnée, aucun calcul n'est possible ; avec une seule valeur, la division par échoue. | `python-doc-statistics` | f18 | Raises StatisticsError if there is not at least one data point. | 22% |
| | |  | f5 | The mean is strongly affected by outliers and is not necessarily a typical example of the data points. | 11% |
| 55 | Si la série représente toute la population d'un seul élément, utilise : Tu rencontres en appelant , , ou sur une liste vide. | `python-doc-statistics` | f3 | Return the sample arithmetic mean of data which can be a sequence or iterable. | 17% |
| | |  | f14 | Return the population standard deviation (the square root of the population variance). | 17% |

## Termes en gras absents du glossaire

- médiane
- écart-type
- quantile

## Sorties de commande sans date de relevé

- aucune
