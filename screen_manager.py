
import logging

import pyautogui
import cv2
from pyscreeze import ImageNotFoundException


class ScreenManager:

    @staticmethod
    def get_all_matches_by_image(image_to_search: str):
        try:
            return list(
                pyautogui.locateAllOnScreen(
                    image=image_to_search,
                    grayscale=True,
                    confidence=0.7
                )
            )

        except ImageNotFoundException:
            logging.info("Imagem não encontrada na tela.")
            return []

        except Exception as ex:
            logging.error(f"Erro ao procurar imagem: {ex}")
            return []
