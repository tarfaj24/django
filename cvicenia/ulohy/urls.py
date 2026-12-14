from django.contrib import admin
from django.urls import path
from ulohy.views import o_mne, ahoj_svet, rozvrh, pozdrav, sucet, kalkulacka, obdlznik, vek, index, super_kalkulacka, bmi, prevod_casu

urlpatterns = [
    path("", index, name="index"),
    path("ahoj_svet/", ahoj_svet, name="ahoj_svet"),
    path("o_mne/", o_mne, name="o_mne"),
    path("rozvrh/", rozvrh, name="rozvrh"),
    path("pozdrav/", pozdrav, name="pozdrav"),
    path("sucet/", sucet, name="sucet"),
    path("kalkulacka/", kalkulacka, name="kalkulacka"),
    path("obdlznik/", obdlznik, name="obdlznik"),
    path("vek/", vek, name="vek"),
    path("super_kalkulacka/", super_kalkulacka, name="super_kalkulacka"),
    path("bmi/", bmi, name="bmi"),
    path("prevod_casu/", prevod_casu, name="prevod_casu"),
	]
