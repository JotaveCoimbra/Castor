#! /usr/bin/env python
import time
import rospy
import subprocess

from flask import Flask, render_template, request
import threading

from std_msgs.msg import Float64
from std_msgs.msg import String
from std_msgs.msg import Bool

######################################
################ ROS #################
######################################
threading.Thread(target=lambda: rospy.init_node('mainMenuHTML', disable_signals=True)).start()
######################################
############# PUBLISHERS #############
######################################
pubEmotions = rospy.Publisher('/emotions', String, queue_size = 10)
pubSpeaker = rospy.Publisher('/speaker', String, queue_size = 10)
pubSpeakerAction = rospy.Publisher('/speakerAction', String, queue_size = 15)
pubMovements = rospy.Publisher('/movements', String, queue_size = 5)
pubCastorSystem = rospy.Publisher('/castor_system', String, queue_size = 5)
######################################
############# MAIN MENU ##############
######################################
app = Flask(__name__)
@app.route("/")
def mainMenu():
    templateData = {
        'title' : 'Main Menu',
    }
    return render_template('mainMenu.html', **templateData)

@app.route("/<action>")
def actionMainMenu(action):
    template = "mainMenu.html"
    if action == "greet":
        pubMovements.publish("wave")
        pubSpeaker.publish("Saludo y Presentacion")

    elif action == "byeamigos":
        pubMovements.publish("wave")
        pubSpeaker.publish("chao_amigos")
    
    elif action == "final":
        pubSpeaker.publish("eso_es_todo_por_hoy")
    
    elif action == "thanks":
        pubSpeaker.publish("gracias_por_jugar_conmigo")

    elif action == "likeplay":
        pubSpeaker.publish("Me_gusta_jugar_hoy")


    elif action == "byeNP":
        pubSpeaker.publish("Nos_vemos_pronto")
        
    elif action == "happyday":
        pubSpeaker.publish("Tengan_un_lindo_dia")

    elif action == "lets_go":
        pubSpeaker.publish("Vamos_a_jugar")
        
    elif action == "Activities":
        template = "mainL2.html"

    elif action == "shutdown":
        template = "shutdown.html"
        
    elif action == "reboot":
        template = "reboot.html"
    templateData = {
        'title' : 'Main Menu',
    }
    return render_template(template, **templateData)

###############################################
#########################################
################ Shutdown ###############
#########################################
@app.route("/shutdown/<action>")
def action1(action):
    if action == "yes":
        pubCastorSystem.publish("shutdown")
        time.sleep(0.5)
        subprocess.call(['sudo', 'shutdown', 'now'], shell=False)
        template = "shutdown.html"

    elif action == "no":
        print("no")
        template = "mainMenu.html"

    templateData = {
        'title' : 'Shutdown',
    }
    return render_template(template, **templateData)

#########################################
################ Reboot #################
#########################################
@app.route("/reboot/<action>")
def action2(action):
    if action == "yes":
        pubCastorSystem.publish("reboot")
        time.sleep(0.5)
        subprocess.call(['sudo', 'reboot', 'now'], shell=False)
        template = "reboot.html"
    elif action == "no":
        template = "mainMenu.html"
    templateData = {
        'title' : 'Reboot',
    }
    return render_template(template, **templateData)
    
##############################################
################# Activities #################
##############################################
@app.route("/Activities/<action>")
def Activities(action):
    template = "mainL2.html"
    if action == "A1":
        template = "L2Act1.html"
    elif action == "A2":
        template = "Presentation.html"
    elif action == "Conv_grupal":
        template = "Conv_grupal.html"

    templateData = {
        'title' : 'Actividades',
    }
    return render_template(template, **templateData)

#########################################################
######################## LVL 1 A 1 ######################
#########################################################
@app.route("/Activities/A1/<action>")
def actionA1(action):
    template = 'L2Act1.html'
    if action == "songBattle":
        pubSpeaker.publish("la_batalla_del_calentamiento")
    elif action == "explain":
        pubSpeaker.publish("Seguir_indicaciones_sargento")

    elif action == "indication3":
        pubSpeaker.publish("salta")
    elif action == "indication10":
        pubSpeaker.publish("Aplaude_2")
    elif action == "indication11":
        pubSpeaker.publish("Una_vuelta")
    elif action == "indication13":
        pubSpeaker.publish("agachar")
    elif action == "indication14":
        pubSpeaker.publish("cara_asombro")
    elif action == "indication15":
        pubSpeaker.publish("cara_enojo")
    elif action == "indication16":
        pubSpeaker.publish("cara_felicidad")
    elif action == "indication17":
        pubSpeaker.publish("cara_miedo")
    elif action == "indication18":
        pubSpeaker.publish("cara_tristeza")
    elif action == "indication19":
        pubSpeaker.publish("toca_boca")
    elif action == "indication20":
        pubSpeaker.publish("toca_codos")
    elif action == "indication21":
        pubSpeaker.publish("toca_cola")
    elif action == "indication22":
        pubSpeaker.publish("toca_nariz")
    elif action == "indication23":
        pubSpeaker.publish("toca_pies")
    elif action == "indication25":
        pubSpeaker.publish("mano_derecha")
    elif action == "indication26":
        pubSpeaker.publish("mano_izquierda")
    elif action == "indication28":
        pubSpeaker.publish("nariz_derecha")
    elif action == "indication29":
        pubSpeaker.publish("nariz_izquierda")

    elif action == "indication49":
        pubSpeaker.publish("aplaude_cinco")
    elif action == "indication51":
        pubSpeaker.publish("da_dos_vueltas")
    elif action == "indication52":
        pubSpeaker.publish("salta_en_un_pie")
    elif action == "indication53":
        pubSpeaker.publish("saca_la_lengua")
    elif action == "indication54":
        pubSpeaker.publish("di_tu_nombre_lengua_afuera")

    elif action == "gj1":
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubSpeaker.publish("los_felicito")
    elif action == "gj3":
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubSpeaker.publish("lo_lograron")
    elif action == "gj5":
        pubSpeaker.publish("lo_hicieron_bien")
    elif action == "gj6":
        pubSpeaker.publish("felicitaciones")
    elif action == "gj7":
        pubSpeaker.publish("excelente")
    elif action == "gj8":
        pubSpeaker.publish("Sigamos_jugando")
    elif action == "nt1":
        pubSpeaker.publish("intenten_otra_vez")
    elif action == "nt2":
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubSpeaker.publish("casi_lo_logran")
    elif action == "nt4":
        pubSpeaker.publish("sigan_asi")
    elif action == "nt5":
        pubSpeaker.publish("asi_es")
    elif action=="nt6":
        pubSpeaker.publish("pueden_hablar_suave")
    elif action=="nt7":
        pubSpeaker.publish("no_escucho")
    elif action=="nt8":
        pubSpeaker.publish("pueden_hablar_fuerte")
    elif action=="nt9":
        pubSpeaker.publish("de_nada")
    elif action=="nt10":
        pubSpeaker.publish("sientense")
    elif action=="nt11":
        pubSpeaker.publish("vengan")
    elif action=="nt12":
        pubSpeaker.publish("pongan_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
    elif action=="t1":
        pubSpeaker.publish("todo_esta_bien")
    elif action=="t2":
        pubSpeaker.publish("no_pasa_nada")
    elif action=="t3":
        pubSpeaker.publish("no")
    elif action=="t4":
        pubSpeaker.publish("mirenme")
    elif action=="t5":
        pubSpeaker.publish("No_griten")
    elif action=="t6":
        pubSpeaker.publish("No_lloren")
    elif action=="t7":
        pubSpeaker.publish("si")
    elif action=="t8":
        pubSpeaker.publish("Gracias")
    elif action=="t9":
        pubSpeaker.publish("alegra_escuchar")
    elif action=="t10":
        pubSpeaker.publish("Se_dice_porfavor")

    template = 'L2Act1.html'
    templateData = {
        'title' : 'Sargento',
    }
    return render_template(template, **templateData)

###################################################################
###################### Presentation ############################
###################################################################
@app.route("/Activities/A2/<action>")
def actionPresent(action):
    template = 'Presentation.html'
    if action == "present1":
        pubMovements.publish("wave")
        pubSpeaker.publish("Saludo y Presentacion")
    elif action == "present2":
        pubMovements.publish("wave")
        pubSpeaker.publish("Saludo Especial")
    elif action == "present3":
        pubSpeaker.publish("Pais Origen")
    elif action == "present4":
        pubSpeaker.publish("Universidad Origen")
    elif action == "present5":
        pubSpeaker.publish("Funcion")
    elif action == "present6":
        pubSpeaker.publish("Trabajo Actual")
    elif action == "present7":
        pubSpeaker.publish("Presentacion_larga")
    elif action == "present8":
        pubMovements.publish("wave")
        pubSpeaker.publish("Presentacion_ingles1")
    elif action == "present9":
        pubSpeaker.publish("Presentacion_ingles2")
    elif action == "present10":
        pubSpeaker.publish("Presentacion_ingles3")
    elif action == "present11":
        pubSpeaker.publish("Presentacion_ingles4")

    template = 'Presentation.html'
    templateData = {
        'title' : 'Presentacion',
    }
    return render_template(template, **templateData)

##############################################
############# Conversacion grupal ############
##############################################
@app.route("/Activities/Conv_grupal/<action>")
def Conv_grupal(action):
    template = "Conv_grupal.html"
    #Bodyparts
    if action == "sayBody":
        pubSpeaker.publish("Actividad_Partes_del_Cuerpo")
        
    elif action == "askHead":
        pubSpeaker.publish("senalen_su_cabeza")
    elif action == "askEyes":
        pubSpeaker.publish("senalen_sus_ojos")
    elif action == "askNose":
        pubSpeaker.publish("senalen_su_nariz")
        
    elif action == "askFeet":
        pubSpeaker.publish("senalen_sus_pies")
    elif action == "askArms":
        pubSpeaker.publish("senalen_sus_brazos")
    elif action == "askStomatch":
        pubSpeaker.publish("senalen_su_barriga")
    elif action == "askShoulders":
        pubSpeaker.publish("senalen_sus_hombros")
    elif action == "askKnees":
        pubSpeaker.publish("senalen_sus_rodillas")
    elif action == "askhair":
        pubSpeaker.publish("senalen_su_cabello")
        
    elif action == "askeyebrows":
        pubSpeaker.publish("senalen_sus_cejas")
    elif action == "askelbow":
        pubSpeaker.publish("senalen_sus_codos")
    elif action == "askneck":
        pubSpeaker.publish("senalen_su_cuello")
    elif action == "askfingers":
        pubSpeaker.publish("senalen_sus_dedos")
    elif action == "askback":
        pubSpeaker.publish("senalen_su_espalda")
    elif action == "askears":
        pubSpeaker.publish("senalen_sus_orejas")
    
    #Maths
    elif action == "count":
        pubSpeaker.publish("contar")
    elif action == "explain":
        pubSpeaker.publish("cuenten_conmigo")
    elif action == "one":
        pubSpeaker.publish("uno")
    elif action == "two":
        pubSpeaker.publish("dos")
    elif action == "tree":
        pubSpeaker.publish("tres")
    elif action == "four":
        pubSpeaker.publish("cuatro")
    elif action == "five":
        pubSpeaker.publish("cinco")
    elif action == "six":
        pubSpeaker.publish("seis")
    elif action == "seven":
        pubSpeaker.publish("siete")
    elif action == "eight":
        pubSpeaker.publish("ocho")
    elif action == "nine":
        pubSpeaker.publish("nueve")
    elif action == "ten":
        pubSpeaker.publish("diez")
    elif action == "sum":
        pubSpeaker.publish("saben_sumar")
    elif action == "substraction":
        pubSpeaker.publish("saben_restar")
    elif action == "howmuch":
        pubSpeaker.publish("cuanto_es")
    elif action == "plus":
        pubSpeaker.publish("mas")
    elif action == "less":
        pubSpeaker.publish("menos")
        
    #Conversation
    elif action == "howRU":
        pubSpeaker.publish("como_estan")
    elif action == "name1":
        pubSpeaker.publish("Como_me_llamo")
    elif action == "color":
        pubSpeaker.publish("Que_color_les_gusta")
    #elif action == "animalFav":
    #    pubSpeaker.publish("Cual_animal") 
    #elif action == "cancionFav":
    #    pubSpeaker.publish("pregunta_cancion_fav")
    #elif action == "liketoplay":
    #    pubSpeaker.publish("gusta_jugar")
    #elif action == "fav_meal":
    #    pubSpeaker.publish("fav_comida")
    #elif action == "name4":
    #    pubSpeaker.publish("recuerdan_nombre")
        
    elif action == "imGood":
        pubSpeaker.publish("Yo_muy_bien")
    elif action == "name2":
        pubSpeaker.publish("Mi_nombre")
    elif action == "age":
        pubSpeaker.publish("10_anos")
    elif action == "Metoo":
        pubSpeaker.publish("Yo_tambien")
    elif action == "Likewise":
        pubSpeaker.publish("El_mio_tambien")
    elif action == "Likewise2":
        pubSpeaker.publish("la_mia_tambien")
    elif action == "lo_tendre_en_cuenta":
        pubSpeaker.publish("lo_tendre_en_cuenta")
    elif action=="Hearthat":
        pubSpeaker.publish("alegra_escuchar")        
    elif action == "ColorGreen":
        pubSpeaker.publish("Mi_color_favorito")
    elif action == "MianimalFav":
        pubSpeaker.publish("Mi_animal_favorito")
    elif action == "DogSound":
        pubSpeaker.publish("El_perro_hace")
    elif action == "deli":
        pubSpeaker.publish("delicioso")
    elif action == "deli2":
        pubSpeaker.publish("rta_son_deliciosas")
    #elif action == "aloneplay":
    #    pubSpeaker.publish("solo_sin_jugar")
    elif action == "Favthings":
        pubSpeaker.publish("Me_gusta_jugar_hoy")
    elif action=="si":
        pubSpeaker.publish("si")
    elif action=="no":
        pubSpeaker.publish("no")
    elif action=="nose":
        pubSpeaker.publish("no_se")
    elif action=="thanks":
        pubSpeaker.publish("Gracias")
    elif action=="yourwelcome":
        pubSpeaker.publish("de_nada")
        
    elif action == "gj1":
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubSpeaker.publish("los_felicito")
    elif action == "gj3":
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubSpeaker.publish("lo_lograron")
    elif action == "gj5":
        pubSpeaker.publish("lo_hicieron_bien")
    elif action == "gj6":
        pubSpeaker.publish("felicitaciones")
    elif action == "gj7":
        pubSpeaker.publish("excelente")
    elif action == "gj8":
        pubSpeaker.publish("Sigamos_jugando")
    elif action == "nt1":
        pubSpeaker.publish("intenten_otra_vez")
    elif action == "nt2":
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubSpeaker.publish("casi_lo_logran")
    elif action == "nt4":
        pubSpeaker.publish("sigan_asi")
    elif action == "nt5":
        pubSpeaker.publish("asi_es")
    elif action=="nt6":
        pubSpeaker.publish("pueden_hablar_suave")
    elif action=="nt7":
        pubSpeaker.publish("no_escucho")
    elif action=="nt8":
        pubSpeaker.publish("pueden_hablar_fuerte")
    elif action=="nt9":
        pubSpeaker.publish("de_nada")
    elif action=="nt10":
        pubSpeaker.publish("sientense")
    elif action=="nt11":
        pubSpeaker.publish("vengan")
    elif action=="nt12":
        pubSpeaker.publish("pongan_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
    elif action=="t1":
        pubSpeaker.publish("todo_esta_bien")
    elif action=="t2":
        pubSpeaker.publish("no_pasa_nada")
    elif action=="t3":
        pubSpeaker.publish("no")
    elif action=="t4":
        pubSpeaker.publish("mirenme")
    elif action=="t5":
        pubSpeaker.publish("No_griten")
    elif action=="t6":
        pubSpeaker.publish("No_lloren")
    elif action=="t7":
        pubSpeaker.publish("si")
    elif action=="t8":
        pubSpeaker.publish("Gracias")
    elif action=="t9":
        pubSpeaker.publish("alegra_escuchar")
    elif action=="t10":
        pubSpeaker.publish("Se_dice_porfavor")

    templateData = {
        'title' : 'Conversation Menu',
    }
    return render_template(template, **templateData)

if __name__ == "__main__":
   app.run(host='0.0.0.0', port=5000, debug=True)
