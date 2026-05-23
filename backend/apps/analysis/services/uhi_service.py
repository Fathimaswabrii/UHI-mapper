from apps.analysis.services.lst_service import LSTService
from apps.analysis.services.population_service import PopulationService


class UHIService:

    @staticmethod
    def calculate_uhi(longitude, latitude):

        lst = LSTService.get_lst(
            longitude,
            latitude
        )

        population = PopulationService.get_population_density(
            longitude,
            latitude
        )

        uhi_score = (
            (lst * 0.7)
            +
            (population * 0.3 / 1000)
        )

        if uhi_score >= 35:
            risk = "Extreme"

        elif uhi_score >= 30:
            risk = "High"

        elif uhi_score >= 25:
            risk = "Moderate"

        else:
            risk = "Low"

        return {
            "lst": round(lst, 2),
            "population_density": round(population, 2),
            "uhi_score": round(uhi_score, 2),
            "risk": risk
        }