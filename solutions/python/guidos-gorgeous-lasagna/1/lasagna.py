
#TODO: define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 500
#TODO: Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining(tiempo):
    """
    esta funcion retorna el tiempo restante de la preparacion
    """
    return EXPECTED_BAKE_TIME - tiempo



def preparation_time_in_minutes(capas):
    """Esta funcion retorna el tiempo que conlleva cada capa de la lasagna"""
    return 2*capas

#TODO: define the 'elapsed_time_in_minutes()' function below.

number_of_layers = 4
elapsed_bake_time = 6

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """
    esta funcion indica cuanto tiempo ha pasado, tomando en cuenta la cantidad de capas y el tiempo transcurrido
    """
    tiempo = 2*number_of_layers + elapsed_bake_time
    return tiempo

# TODO: Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
