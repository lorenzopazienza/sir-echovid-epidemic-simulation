# SIR_ECHovid: an agent-based epidemic simulation

School project from *Modelli per le epidemie 2.0*, a lab of the [Research in Action](https://researchinaction.it/) (RiA) program at G.B. Grassi Science-Focused High School, Latina, Italy, run in collaboration with the Department of Mathematics of Sapienza University of Rome in the 2022/23 school year. The project was part of the school’s PCTO (alternanza scuola-lavoro, the Italian school-work program) and was carried out in our fourth year (class 4H).

**Students:** Alessio De Cesare, Stefano Manauzzi, Lorenzo Pazienza, Francesco Scaldarella, and Lavinia Soldera
**Coordinated by:** Prof. Gualtiero Grassucci (G.B. Grassi Science-Focused High School), with Prof. Eugenio Montefusco (Sapienza University of Rome)

## What it is

SIR_ECHovid is a rewrite of SIR_ECovid, an app built by an earlier RiA group in 2020. It simulates the spread of an epidemic in a population of individuals placed on a grid, following the SIR (Susceptible, Infected, Removed) scheme with random encounters. The app was designed in Blockly, with Google Sheets for the output; `SIR_ECHovid.py` is the Python version of the program, generated from the Blockly blocks.

The code in `SIR_ECHovid.py` is in Italian, as exported from the original Blockly program. `SIR_ECHovid_en.py` is the same program with names, comments, and docstrings translated into English; the logic is unchanged, and with the same random seed both files give identical output. Main names in the original: *infettivi* (infected), *guariti* (recovered), *deceduti* (deceased), *distanziamento* (distancing), *interazioni* (interactions), *giorno* (day), *CreaMatrice* (create grid).

## How the model works

Each cell of the grid is one individual, and its value is its state:

| Value | State |
|---|---|
| `0` | susceptible |
| `> 0` | infected (the number of days since infection) |
| `-1` | dead |
| `<= -2` | recovered |

Every simulated day:

1. Each individual has a fixed number of encounters. For each encounter, the other individual is chosen at random around it, with distances drawn from a Gaussian-like distribution, so nearby individuals are met more often than distant ones.
2. If one of the two is infected and the other susceptible, the susceptible one becomes infected with probability lambda divided by the social-distancing factor.
3. At the end of the day, every infected individual moves one day further from infection, then dies with probability tau or, if not, recovers with probability gamma.
4. The numbers of infected, dead, and recovered individuals are added to the daily history.

The parameters are set with `Inizializzazione(sigma, lambda, gamma, tau, distanziamento, interazioni)`:

| Parameter | Meaning |
|---|---|
| `sigma` | spread of the encounter distance on the grid |
| `lambda` | probability of contagion in an encounter |
| `gamma` | daily probability of recovery |
| `tau` | daily probability of death |
| `distanziamento` | social-distancing factor (contagion probability is divided by it) |
| `interazioni` | encounters per individual per day |

## Running it

The script uses only the Python standard library:

```bash
python3 SIR_ECHovid.py      # original (Italian)
python3 SIR_ECHovid_en.py   # English translation
```

The example at the end of the file sets the parameters, creates a 5 × 5 population with 2 random initial infections, runs 10 days, and prints the daily number of infected individuals and the final grid. Change the values there to try other scenarios.

## The booklet

Besides the app, a goal of the project was to write a booklet (in Italian) that students at other high schools could use to carry out the same lab. It explains the model, the app, and the comparison of the simulations with real COVID-19 data for the province of Latina:

- Booklet: [Modelli per le epidemie 2.0](http://researchinaction.it/materials/18-Modelli-per-le-epidemie-20.pdf)
- Article: [Una nuova app per lo studio delle epidemie](https://researchinaction.it/2023/05/20/una-nuova-app-per-lo-studio-delle-epidemie/), Research in Action, 20 May 2023

## License

Released under the MIT License (see [`LICENSE`](LICENSE)).
