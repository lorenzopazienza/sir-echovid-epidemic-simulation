import random
import math
from numbers import Number

infected = None
gamma = None
sigma = None
tau = None
distancing = None
recovered = None
deceased = None
infected_history = None
deceased_history = None
recovered_history = None

def upRange(start, stop, step):
  while start <= stop:
    yield start
    start += abs(step)

def downRange(start, stop, step):
  while start >= stop:
    yield start
    start -= abs(step)

"""Creates a matrix with c columns and r rows.
The matrix is implemented as a list of lists in which
each element is a row, and each row is a list of elements.
Parameters:
c, r: the number of columns and rows of the matrix (two natural numbers)
Returns:
    the matrix (a list)
"""
def CreateMatrix(c, r):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, m, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  m = []
  if r > 1 and c > 1:
    for i in (1 <= float(r)) and upRange(1, float(r), 1) or downRange(1, float(r), 1):
      new_row = []
      for j in (1 <= float(c)) and upRange(1, float(c), 1) or downRange(1, float(c), 1):
        new_row.append(0)
      m.append(new_row)
  return m

"""Initializes the parameters and variables of the simulation. Initializes
the lists with the history of the numbers of infected, deceased, and recovered.
Parameters:
param_sigma: variance, used to determine the distance
of the individual to interact with (a real number)
param_lambda: infection rate, probability that an
infected individual infects a susceptible one (a real number)
param_gamma: recovery rate, probability
that an infected individual recovers (a real number)
param_tau: mortality rate, probability that an infected individual dies (a real number)
param_distancing: value that affects social distancing (a real number)
param_interactions: number of interactions of each individual per day
Returns:
    nothing
"""
def Initialize(param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions):
  global c, r, m, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  sigma = param_sigma
  lambda2 = param_lambda
  gamma = param_gamma
  tau = param_tau
  distancing = param_distancing
  interactions = param_interactions
  deceased_history = []
  deceased_history.append(0)
  infected_history = []
  infected_history.append(0)
  recovered_history = []
  recovered_history.append(0)

"""Returns the number of rows of a matrix (the
matrix is implemented as a list of lists).
Parameters:
    m: the matrix (a list)
Returns:
the number of rows (a natural number, the length of the list)
"""
def MatrixRows(m):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  return len(m)

"""Sets up an initial situation by placing some
infected individuals in randomly chosen positions.
Parameters:
    m: the matrix (a list)
    infected: the number of infected individuals to place
Returns:
the matrix modified by the presence of the infected individuals (a list)
"""
def RandomInitialState(m, infected):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  for count in range(int(infected)):
    c = random.randint(1, MatrixColumns(m))
    r = random.randint(1, MatrixColumns(m))
    while ReadMatrixElement(m, c, r) > 0:
      c = random.randint(1, MatrixColumns(m))
      r = random.randint(1, MatrixColumns(m))
    WriteMatrixElement(m, c, r, 1)
  infected_history[0] = infected
  return m

"""Main procedure of the application: runs the simulation.
Calls SpreadContagion, EndOfDay, and Results.
Parameters:
    m: matrix of the population
duration: time units (days) of the simulation (a natural number)
partial_output: if True, shows the state of the simulation at every time unit
Returns:
    the matrix (a list) with the final situation
"""
def SimulateSIR(m, duration, partial_output):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  for day in (1 <= float(duration)) and upRange(1, float(duration), 1) or downRange(1, float(duration), 1):
    if not SpreadContagion(m, interactions):
      return False
    EndOfDay(m)
    day_results = Results(m)
    if partial_output:
      print(day_results)
  return m

"""Returns the number of columns of a matrix (implemented as a
list of lists). Takes one element of the matrix (a list)
and counts its elements (the number of columns).
Parameters:
    m: the matrix (a list)
Returns:
the number of columns (a natural number, the length of a row)
"""
def MatrixColumns(m):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  first_row = m[0]
  return len(first_row)

"""Determines a random value using a random distribution
whose expected value is mu and whose variance is sigma. In practice,
a random ordinate is chosen between zero and the maximum of the
Gaussian, and then an abscissa is determined between the mean and
the abscissa corresponding to the randomly chosen ordinate.
Parameters:
    mu: expected value (a real number)
sigma: variance; the smaller it is, the "closer" the random
value is to the expected value (a real number)
"""
def RandomNearMean(mu, sigma):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, m, infected, duration, partial_output, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  if random.random() < 0.5:
    sign = 1
  else:
    sign = -1
  sqrt_argument = math.sqrt(-2 * math.log((random.random() * (1 / (sigma * math.sqrt(2 * math.pi)))) * (sigma * math.sqrt(2 * math.pi))))
  random_value = math.ceil(mu + sign * (sigma * sqrt_argument))
  return random_value

"""Writes a value in a specific position of a
matrix (the matrix is implemented as a list of lists).
Parameters:
    m: the matrix (a list)
c, r: the position of the element (two natural
numbers), column and row in the matrix
value: the value to put in the element of the matrix (of any type)
Returns:
    nothing
"""
def WriteMatrixElement(m, c, r, value):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, infected, duration, partial_output, mu, sigma, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  if c >= 1 and c <= MatrixColumns(m):
    if r >= 1 and r <= MatrixRows(m):
      target_row = m[int(r - 1)]
      target_row[int(c - 1)] = value

"""Chooses an individual in the population other than the one
under examination (used by the Contagion function to simulate encounters,
the interactions between individuals). The choice is made by computing a
random row and column with the RandomNearMean function.
Parameters:
    m: the matrix of the population (a list)
c, r: position in the matrix of the individual under examination (two natural numbers)
Returns:
a list with the column and row of the chosen element (other than the one under examination)
"""
def ChooseIndividual(m, c, r):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  new_c = c
  new_r = r
  # Keeps choosing an individual (a column and a row
  # of the matrix) until the chosen individual is different from the one
  # under examination (at least one of column and row is different)
  while new_c == c and new_r == r:
    new_c = RandomNearMean(c, sigma)
    new_r = RandomNearMean(r, sigma)
    if new_c < 1 or new_c > MatrixColumns(m):
      new_c = c
      new_r = r
    elif new_r < 1 or new_r > MatrixRows(m):
      new_c = c
      new_r = r
  return [new_c, new_r]

"""Gets the value in a specific position of a
matrix (the matrix is implemented as a list of lists).
Parameters:
    m: the matrix (a list)
c, r: the position of the element (two natural
numbers), column and row in the matrix
Returns:
the content of the element of the matrix (of any type)
"""
def ReadMatrixElement(m, c, r):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  if c < 1 or c > MatrixColumns(m):
    return float('inf')
  if r < 1 or r > MatrixRows(m):
    return float('inf')
  target_row = m[int(r - 1)]
  return target_row[int(c - 1)]

"""Simulates the interactions, the encounters, of a specific individual with
another one chosen at random by calling the ChooseIndividual function.
Parameters:
    m: the matrix of the population (a list)
row, column: the position of the individual in the matrix (two natural numbers)
Returns:
    nothing
"""
def Contagion(m, row, column):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, duration, partial_output, mu, sigma, value, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  person_a = ReadMatrixElement(m, column, row)
  x1 = column
  y1 = row
  # Chooses an individual other than the one under examination; the variable
  # coordinates holds the column and the row of the chosen individual.
  coordinates = ChooseIndividual(m, column, row)
  x2 = coordinates[0]
  y2 = coordinates[-1]
  person_b = ReadMatrixElement(m, x2, y2)
  # Checks whether contagion happens, in other words checks whether only
  # one of the two individuals is infected and only one is susceptible.
  if person_a == 0 and person_b > 0 or person_b == 0 and person_a > 0:
    # Contagion happens with a probability equal to lambda weighted by distancing.
    if random.random() < lambda2 / distancing:
      if person_a == 0:
        WriteMatrixElement(m, x1, y1, 1)
      else:
        WriteMatrixElement(m, x2, y2, 1)

"""Computes the distance between two elements of the matrix as if they were two
points on a Cartesian plane, with row and column as ordinate and abscissa.
Parameters:
    m: the matrix (a list)
x1, y1: the position of the first element (two natural
numbers), column and row of this element in the matrix
x2, y2: the position of the second element (two natural
numbers), column and row of this element in the matrix
Returns:
the Cartesian distance between the two elements (a real number)
"""
def MatrixDistance(m, x1, y1, x2, y2):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, duration, partial_output, mu, sigma, value, row, column, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  d = x1 ** 2 + y1 ** 2
  d = (d if isinstance(d, Number) else 0) + (x2 ** 2 + y2 ** 2)
  return math.sqrt(d)

"""Simulates the interaction of every individual in the population and follows
the development of the contagion by calling the Contagion function.
Parameters:
    m: the matrix (a list)
interactions: the number of interactions, of encounters, of
each individual in the population (a natural number)
Returns:
    True if there are no errors
"""
def SpreadContagion(m, interactions):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  row_end = float(MatrixRows(m))
  for row in (1 <= row_end) and upRange(1, row_end, 1) or downRange(1, row_end, 1):
    column_end = float(MatrixColumns(m))
    for column in (1 <= column_end) and upRange(1, column_end, 1) or downRange(1, column_end, 1):
      for count2 in range(int(interactions)):
        Contagion(m, row, column)
  return True

"""Shows the content of the matrix. Debug function.
Parameters:
    m: the matrix (a list)
Returns:
    nothing
"""
def PrintMatrix(m):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  i_end = float(MatrixRows(m))
  for i in (1 <= i_end) and upRange(1, i_end, 1) or downRange(1, i_end, 1):
    print(m[int(i - 1)])

"""Determines the state of the simulation at the end of each time
unit (day). In short: increases by one the state of the
infected individuals (for an infected individual, the state is the number of days
since infection); checks whether an infected individual recovers or dies.
Parameters:
    m: the matrix (a list of lists)
Returns:
    nothing
"""
def EndOfDay(m):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  row_end2 = float(MatrixRows(m))
  for row in (1 <= row_end2) and upRange(1, row_end2, 1) or downRange(1, row_end2, 1):
    column_end2 = float(MatrixColumns(m))
    for column in (1 <= column_end2) and upRange(1, column_end2, 1) or downRange(1, column_end2, 1):
      individual_state = ReadMatrixElement(m, column, row)
      # If the individual is infected (state greater than
      # zero), increases it: one more day since infection
      if individual_state > 0:
        individual_state = (individual_state if isinstance(individual_state, Number) else 0) + 1
        # Gamma is the recovery rate, the
        # probability that an infected individual is removed (recovered)
        # Tau is the mortality rate, the probability
        # that an infected individual is removed (deceased)
        if random.random() < tau:
          individual_state = -1
        elif random.random() < gamma:
          individual_state = -2
        WriteMatrixElement(m, column, row, individual_state)

"""Turns the content of a matrix into a string
(the matrix is implemented as a list of lists).
Elements are separated by a comma, and each row is enclosed
in [ and ] and separated by a comma from the next row.
Parameters:
    m: matrix (a list of lists)
Returns:
    a text string with the elements of the matrix
"""
def MatrixText(m):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  matrix_string = '['
  i_end2 = float(len(m))
  for i in (1 <= i_end2) and upRange(1, i_end2, 1) or downRange(1, i_end2, 1):
    matrix_string = str(matrix_string) + str(''.join([str(x) for x in ['[', m[int(i - 1)], ']']]))
    if i < len(m):
      matrix_string = str(matrix_string) + ','
  matrix_string = str(matrix_string) + ']'
  return matrix_string

"""Determines the current numbers of infected, recovered, and deceased.
The values are stored in three lists (global variables).
Parameters:
    m: the matrix (a list)
Returns:
a list of three elements: current infected, deceased, and recovered
"""
def Results(m):
  global param_sigma, param_lambda, param_gamma, param_tau, param_distancing, param_interactions, c, r, infected, duration, partial_output, mu, sigma, value, row, column, x1, y1, x2, y2, interactions, day, first_row, random_value, new_c, person_a, d, i, matrix_string, lambda2, sign, sqrt_argument, new_r, target_row, recovered, deceased, gamma, infected_history, individual_state, new_row, tau, day_results, coordinates, j, distancing, deceased_history, person_b, recovered_history
  infected = 0
  recovered = 0
  deceased = 0
  row_end3 = float(MatrixRows(m))
  for row in (1 <= row_end3) and upRange(1, row_end3, 1) or downRange(1, row_end3, 1):
    column_end3 = float(MatrixColumns(m))
    for column in (1 <= column_end3) and upRange(1, column_end3, 1) or downRange(1, column_end3, 1):
      individual_state = ReadMatrixElement(m, column, row)
      if individual_state > 0:
        infected = (infected if isinstance(infected, Number) else 0) + 1
      elif individual_state == -1:
        deceased = (deceased if isinstance(deceased, Number) else 0) + 1
      elif individual_state <= -2:
        recovered = (recovered if isinstance(recovered, Number) else 0) + 1
  infected_history.append(infected)
  deceased_history.append(deceased)
  recovered_history.append(recovered)
  return [infected, recovered, deceased]


Initialize(4, 0.06, 0.05, 0.05, 1, 4)
m = CreateMatrix(5, 5)
m = RandomInitialState(m, 2)
m = SimulateSIR(m, 10, False)
print(infected_history)
print(MatrixText(m))
