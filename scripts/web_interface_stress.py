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
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("hola")
        
    elif action == "greetPN":
        template = "mainGreet.html"
        
    elif action == "lets_go":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Vamos_a_jugar")

    elif action == "bye":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("chao_amigo")
    
    elif action == "final":
        pubEmotions.publish("talk")
        pubSpeaker.publish("eso_es_todo_por_hoy")
    
    elif action == "thanks":
        pubEmotions.publish("talk")
        pubSpeaker.publish("gracias_por_jugar_conmigo")

    elif action == "likeplay":
        pubEmotions.publish("talk")
        pubSpeaker.publish("me_gusto_jugar_contigo")


    elif action == "byeNP":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Nos_vemos_pronto")
        
    elif action == "happyday":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Ten_un_lindo_dia")
        

    elif action == "hifiveinstruction":
        pubEmotions.publish("talk")
        pubSpeaker.publish("choca_los_cinco")
        
    elif action == "highfive":
        pubMovements.publish("highfive")
        
    elif action == "bajar_brazo":
        pubMovements.publish("neutral")
        
    elif action == "Participants":
        template = "Participantes.html"
        
    elif action == "Conversation":
        template = "Conv_estres.html"

    elif action == "shutdown":
        template = "shutdown.html"
        
    elif action == "reboot":
        template = "reboot.html"
    templateData = {
        'title' : 'Main Menu',
    }
    return render_template(template, **templateData)

###############################################
################ Greet per Name ###############
###############################################
@app.route("/greet/<action>")
def actionGreetMenu(action):
    template = "mainGreet.html"
    if action == "name1":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("hola_leon")
    elif action == "name2":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("hola_gabriel")
    elif action == "name3":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("hola_dario")
    elif action == "name4":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("hola_diego")
    elif action == "name5":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("hola_mateo")
    elif action == "name6":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("hola_santy")
    elif action == "name7":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("hola_gaspar")
    elif action == "name8":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("hola_cedrick")

    templateData = {
        'title' : 'Greet Menu',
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
################ Actions ###############
##############################################
@app.route("/participants/<action>")
def Part(action):    
    if action == "P1":
        template = 'P1.html'
    elif action == "P2":
        template = 'P2.html'
    elif action == "P3":
        template = 'P3.html' 
    elif action == "P4":
        template = 'P4.html' 
    elif action == "P5":
        template = 'P5.html' 
    elif action == "P6":
        template = 'P6.html' 
    elif action == "P7":
        template = 'P7.html' 
    elif action == "P8":
        template = 'P8.html' 

    templateData = {
        'title' : 'Participantes',
    }
    return render_template(template, **templateData)

##############################################
################ Conversation ###############
###############################################
@app.route("/Conv_stress/<action>")
def Conversation(action):
    template = "Conv_estres.html"
    if action == "howRU":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Como_estas")
    elif action == "name1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Como_me_llamo")
    elif action == "color":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Que_color_te_gusta")
    elif action == "animalFav":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Cual_animal") 
    elif action == "liketoplay":
        pubEmotions.publish("talk")
        pubSpeaker.publish("gusta_jugar")
        
        
    elif action == "imGood":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Yo_muy_bien")
    elif action == "name2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Mi_nombre")
    elif action == "age":
        pubEmotions.publish("talk")
        pubSpeaker.publish("10_anos")
    elif action == "Metoo":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Yo_tambien")
    elif action == "Likewise":
        pubEmotions.publish("talk")
        pubSpeaker.publish("El_mio_tambien")
    elif action == "Likewise2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("la_mia_tambien")
    elif action == "lo_tendre_en_cuenta":
        pubEmotions.publish("talk")
        pubSpeaker.publish("lo_tendre_en_cuenta")
    elif action == "Hearthat":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
    elif action == "ColorGreen":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Mi_color_favorito")
    elif action == "MianimalFav":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Mi_animal_favorito")
    elif action == "DogSound":
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("El_perro_hace")
    elif action == "Favthings":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Me_gusta_jugar_contigo")
    elif action == "si":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action == "no":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")
    elif action == "thanks":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action == "yourwelcome":
        pubEmotions.publish("talk")
        pubSpeaker.publish("de_nada")
    


    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
    elif action == "gj6":
        pubEmotions.publish("happy")
        pubSpeaker.publish("felicitaciones")
    elif action == "gj7":
        pubEmotions.publish("happy")
        pubSpeaker.publish("excelente")
    elif action == "gj8":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Sigamos_jugando")


    elif action == "nt1":
        pubEmotions.publish("sad")
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("de_nada")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "no_pegar":
        pubSpeaker.publish("No_me_pegues_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "lastimar":
        pubSpeaker.publish("Me_estas_lastimando")
        time.sleep(0.5)
        pubEmotions.publish("sad")
    elif action=="t1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R4P1")
    elif action=="t2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R5P1")
    elif action=="t3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")
    elif action=="t4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="t7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action=="t8":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action=="t9":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
    elif action=="t10":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")

    templateData = {
        'title' : 'Conversation',
    }
    return render_template(template, **templateData)
##############################################
#################### P1 ######################
##############################################
@app.route("/participants/P1/<action>")
def P1(action):
    template = 'P1.html'
    if action == "name":
        pubEmotions.publish("talk")
        pubSpeaker.publish("name1")
    elif action == "PEC1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC1P1")
    elif action == "PEC2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC2P1")
    elif action == "PEC3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC3P1")
    elif action == "PEC4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC4P1")
    elif action == "PEC5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC5P1")
    elif action == "PEC6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC6P1")
    elif action == "PEC7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P1")
    elif action == "V1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V1P1")
    elif action == "V2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V2P1")
    elif action == "V3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V3P1")
    elif action == "V4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V4P1")
    elif action == "N1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N1P1")
    elif action == "N2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N2P1")
    elif action == "N3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N3P1")
    elif action == "R1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R1P1")
    elif action == "R2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R2P1")
    elif action == "R3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R3P1")
    elif action == "R4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R4P1")
    elif action == "R5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R5P1")
        
    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("excelente")
    elif action == "gj6":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Sigamos_jugando")


    elif action == "nt1":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("tu_puedes")
    elif action=="nt4":
        pubEmotions.publish("sad")
        pubSpeaker.publish("de_nada")
    elif action=="nt5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action=="nt6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action=="nt7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
        
        
    elif action == "nt8":
        pubSpeaker.publish("Me_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt9":
        pubSpeaker.publish("No_me_pegues_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt10":
        pubSpeaker.publish("Me_estas_lastimando")
        time.sleep(0.5)
        pubEmotions.publish("sad")
    elif action=="nt11":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="nt12":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="nt13":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")        
        
    elif action=="nt14":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt15":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt16":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")    
    elif action=="nt17":
        pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t18":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")


    elif action == "happy":
        pubEmotions.publish("happy")
    elif action == "sad":
        pubEmotions.publish("sad")
    elif action == "angry":
        pubEmotions.publish("angry")
    elif action == "surprise":
        pubEmotions.publish("surprise")
    elif action == "neutral":
        pubEmotions.publish("neutral")
    

    templateData = {
        'title' : 'P1',
    }
    return render_template(template, **templateData)

##############################################
#################### P2 ######################
##############################################
@app.route("/participants/P2/<action>")
def P2(action):
    template = 'P2.html'
    if action == "name":
        pubEmotions.publish("talk")
        pubSpeaker.publish("name2")
    elif action == "PEC1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC1P1")
    elif action == "PEC2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC2P2")
    elif action == "PEC3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC3P2")
    elif action == "PEC4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC4P2")
    elif action == "PEC5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC5P2")
    elif action == "PEC6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC6P1")
    elif action == "PEC7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V2P1")
    elif action == "V3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V3P2")
    elif action == "V4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V4P2")
    elif action == "N1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N1P1")
    elif action == "N2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N2P2")
    elif action == "N3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N3P1")
    elif action == "R1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R1P1")
    elif action == "R2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R2P1")
    elif action == "R3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R3P1")
    elif action == "R4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R4P1")
    elif action == "R5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R5P1")
        
    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("excelente")
    elif action == "gj6":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Sigamos_jugando")


    elif action == "nt1":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("tu_puedes")
    elif action=="nt4":
        pubEmotions.publish("sad")
        pubSpeaker.publish("de_nada")
    elif action=="nt5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action=="nt6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action=="nt7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
        
        
    elif action == "nt8":
        pubSpeaker.publish("Me_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt9":
        pubSpeaker.publish("No_me_pegues_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt10":
        pubSpeaker.publish("Me_estas_lastimando")
        time.sleep(0.5)
        pubEmotions.publish("sad")
    elif action=="nt11":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="nt12":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="nt13":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")        
        
        
        
    
    elif action=="nt14":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt15":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt16":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")    
    elif action=="nt17":
        pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t18":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")


    elif action == "happy":
        pubEmotions.publish("happy")
    elif action == "sad":
        pubEmotions.publish("sad")
    elif action == "angry":
        pubEmotions.publish("angry")
    elif action == "surprise":
        pubEmotions.publish("surprise")
    elif action == "neutral":
        pubEmotions.publish("neutral")
    

    templateData = {
        'title' : 'P2',
    }
    return render_template(template, **templateData)
##############################################
#################### P3 ######################
##############################################
@app.route("/participants/P3/<action>")
def P3(action):
    template = 'P3.html'
    if action == "name":
        pubEmotions.publish("talk")
        pubSpeaker.publish("name3")
    elif action == "PEC1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC1P1")
    elif action == "PEC2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC2P3")
    elif action == "PEC3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC3P3")
    elif action == "PEC4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC4P3")
    elif action == "PEC5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC5P3")
    elif action == "PEC6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC6P3")
    elif action == "PEC7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V2P1")
    elif action == "V3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V3P3")
    elif action == "V4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V4P3")
    elif action == "N1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N1P1")
    elif action == "N2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N2P2")
    elif action == "N3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N3P1")
    elif action == "R1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R1P1")
    elif action == "R2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R2P1")
    elif action == "R3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R3P1")
    elif action == "R4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R4P1")
    elif action == "R5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R5P1")
        
    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("excelente")
    elif action == "gj6":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Sigamos_jugando")


    elif action == "nt1":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("tu_puedes")
    elif action=="nt4":
        pubEmotions.publish("sad")
        pubSpeaker.publish("de_nada")
    elif action=="nt5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action=="nt6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action=="nt7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
        
        
    elif action == "nt8":
        pubSpeaker.publish("Me_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt9":
        pubSpeaker.publish("No_me_pegues_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt10":
        pubSpeaker.publish("Me_estas_lastimando")
        time.sleep(0.5)
        pubEmotions.publish("sad")
    elif action=="nt11":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="nt12":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="nt13":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")        
        
        
        
    
    elif action=="nt14":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt15":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt16":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")    
    elif action=="nt17":
        pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t18":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")


    elif action == "happy":
        pubEmotions.publish("happy")
    elif action == "sad":
        pubEmotions.publish("sad")
    elif action == "angry":
        pubEmotions.publish("angry")
    elif action == "surprise":
        pubEmotions.publish("surprise")
    elif action == "neutral":
        pubEmotions.publish("neutral")
    

    templateData = {
        'title' : 'P3',
    }
    return render_template(template, **templateData)
##############################################
#################### P4 ######################
##############################################
@app.route("/participants/P4/<action>")
def P4(action):
    template = 'P4.html'
    if action == "name":
        pubEmotions.publish("talk")
        pubSpeaker.publish("name4")
    elif action == "PEC1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC1P1")
    elif action == "PEC2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC2P3")
    elif action == "PEC3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC3P3")
    elif action == "PEC4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC4P3")
    elif action == "PEC5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC5P3")
    elif action == "PEC6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC6P3")
    elif action == "PEC7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V2P1")
    elif action == "V3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V3P3")
    elif action == "V4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V4P3")
    elif action == "N1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N1P1")
    elif action == "N2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N2P2")
    elif action == "N3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N3P1")
    elif action == "R1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R1P1")
    elif action == "R2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R2P1")
    elif action == "R3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R3P1")
    elif action == "R4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R4P1")
    elif action == "R5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R5P1")
        
    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("excelente")
    elif action == "gj6":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Sigamos_jugando")


    elif action == "nt1":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("tu_puedes")
    elif action=="nt4":
        pubEmotions.publish("sad")
        pubSpeaker.publish("de_nada")
    elif action=="nt5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action=="nt6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action=="nt7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
        
        
    elif action == "nt8":
        pubSpeaker.publish("Me_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt9":
        pubSpeaker.publish("No_me_pegues_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt10":
        pubSpeaker.publish("Me_estas_lastimando")
        time.sleep(0.5)
        pubEmotions.publish("sad")
    elif action=="nt11":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="nt12":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="nt13":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")        
        
        
        
    
    elif action=="nt14":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt15":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt16":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")    
    elif action=="nt17":
        pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t18":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")


    elif action == "happy":
        pubEmotions.publish("happy")
    elif action == "sad":
        pubEmotions.publish("sad")
    elif action == "angry":
        pubEmotions.publish("angry")
    elif action == "surprise":
        pubEmotions.publish("surprise")
    elif action == "neutral":
        pubEmotions.publish("neutral")
    

    templateData = {
        'title' : 'P4',
    }
    return render_template(template, **templateData)
##############################################
#################### P5 ######################
##############################################
@app.route("/participants/P5/<action>")
def P5(action):
    template = 'P5.html'
    if action == "name":
        pubEmotions.publish("talk")
        pubSpeaker.publish("name5")
    elif action == "PEC1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC1P1")
    elif action == "PEC2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC2P3")
    elif action == "PEC3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC3P3")
    elif action == "PEC4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC4P3")
    elif action == "PEC5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC5P3")
    elif action == "PEC6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC6P3")
    elif action == "PEC7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V2P1")
    elif action == "V3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V3P3")
    elif action == "V4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V4P3")
    elif action == "N1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N1P1")
    elif action == "N2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N2P2")
    elif action == "N3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N3P1")
    elif action == "R1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R1P1")
    elif action == "R2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R2P1")
    elif action == "R3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R3P1")
    elif action == "R4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R4P1")
    elif action == "R5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R5P1")
        
    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("excelente")
    elif action == "gj6":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Sigamos_jugando")


    elif action == "nt1":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("tu_puedes")
    elif action=="nt4":
        pubEmotions.publish("sad")
        pubSpeaker.publish("de_nada")
    elif action=="nt5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action=="nt6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action=="nt7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
        
        
    elif action == "nt8":
        pubSpeaker.publish("Me_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt9":
        pubSpeaker.publish("No_me_pegues_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt10":
        pubSpeaker.publish("Me_estas_lastimando")
        time.sleep(0.5)
        pubEmotions.publish("sad")
    elif action=="nt11":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="nt12":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="nt13":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")        
        
        
        
    
    elif action=="nt14":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt15":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt16":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")    
    elif action=="nt17":
        pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t18":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")


    elif action == "happy":
        pubEmotions.publish("happy")
    elif action == "sad":
        pubEmotions.publish("sad")
    elif action == "angry":
        pubEmotions.publish("angry")
    elif action == "surprise":
        pubEmotions.publish("surprise")
    elif action == "neutral":
        pubEmotions.publish("neutral")
    

    templateData = {
        'title' : 'P5',
    }
    return render_template(template, **templateData)
    
##############################################
#################### P6 ######################
##############################################
@app.route("/participants/P6/<action>")
def P6(action):
    template = 'P6.html'
    if action == "name":
        pubEmotions.publish("talk")
        pubSpeaker.publish("name6")
    elif action == "PEC1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC1P1")
    elif action == "PEC2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC2P2")
    elif action == "PEC3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC3P2")
    elif action == "PEC4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC4P2")
    elif action == "PEC5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC5P2")
    elif action == "PEC6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC6P1")
    elif action == "PEC7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V2P1")
    elif action == "V3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V3P2")
    elif action == "V4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V4P2")
    elif action == "N1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N1P1")
    elif action == "N2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N2P2")
    elif action == "N3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N3P1")
    elif action == "R1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R1P1")
    elif action == "R2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R2P1")
    elif action == "R3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R3P1")
    elif action == "R4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R4P1")
    elif action == "R5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R5P1")
        
    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("excelente")
    elif action == "gj6":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Sigamos_jugando")


    elif action == "nt1":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("tu_puedes")
    elif action=="nt4":
        pubEmotions.publish("sad")
        pubSpeaker.publish("de_nada")
    elif action=="nt5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action=="nt6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action=="nt7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
        
        
    elif action == "nt8":
        pubSpeaker.publish("Me_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt9":
        pubSpeaker.publish("No_me_pegues_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt10":
        pubSpeaker.publish("Me_estas_lastimando")
        time.sleep(0.5)
        pubEmotions.publish("sad")
    elif action=="nt11":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="nt12":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="nt13":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")        
        
        
        
    
    elif action=="nt14":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt15":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt16":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")    
    elif action=="nt17":
        pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t18":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")


    elif action == "happy":
        pubEmotions.publish("happy")
    elif action == "sad":
        pubEmotions.publish("sad")
    elif action == "angry":
        pubEmotions.publish("angry")
    elif action == "surprise":
        pubEmotions.publish("surprise")
    elif action == "neutral":
        pubEmotions.publish("neutral")
    

    templateData = {
        'title' : 'P6',
    }
    return render_template(template, **templateData)
    
##############################################
#################### P7 ######################
##############################################
@app.route("/participants/P7/<action>")
def P7(action):
    template = 'P7.html'
    if action == "name":
        pubEmotions.publish("talk")
        pubSpeaker.publish("name7")
    elif action == "PEC1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC1P7")
    elif action == "PEC2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC2P3")
    elif action == "PEC3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC3P7")
    elif action == "PEC4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC4P3")
    elif action == "PEC5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC5P7")
    elif action == "PEC6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC6P3")
    elif action == "PEC7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V2P1")
    elif action == "V3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V3P3")
    elif action == "V4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V4P7")
    elif action == "N1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N1P1")
    elif action == "N2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N2P2")
    elif action == "N3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N3P1")
    elif action == "R1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R1P1")
    elif action == "R2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R2P1")
    elif action == "R3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R3P1")
    elif action == "R4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R4P1")
    elif action == "R5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R5P1")
        
    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("excelente")
    elif action == "gj6":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Sigamos_jugando")


    elif action == "nt1":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("tu_puedes")
    elif action=="nt4":
        pubEmotions.publish("sad")
        pubSpeaker.publish("de_nada")
    elif action=="nt5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action=="nt6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action=="nt7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
        
        
    elif action == "nt8":
        pubSpeaker.publish("Me_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt9":
        pubSpeaker.publish("No_me_pegues_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt10":
        pubSpeaker.publish("Me_estas_lastimando")
        time.sleep(0.5)
        pubEmotions.publish("sad")
    elif action=="nt11":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="nt12":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="nt13":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")        
        
        
        
    
    elif action=="nt14":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt15":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt16":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")    
    elif action=="nt17":
        pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t18":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")


    elif action == "happy":
        pubEmotions.publish("happy")
    elif action == "sad":
        pubEmotions.publish("sad")
    elif action == "angry":
        pubEmotions.publish("angry")
    elif action == "surprise":
        pubEmotions.publish("surprise")
    elif action == "neutral":
        pubEmotions.publish("neutral")
    

    templateData = {
        'title' : 'P7',
    }
    return render_template(template, **templateData)
##############################################
#################### P8 ######################
##############################################
@app.route("/participants/P8/<action>")
def P8(action):
    template = 'P8.html'
    if action == "name":
        pubEmotions.publish("talk")
        pubSpeaker.publish("name8")
    elif action == "PEC1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC1P1")
    elif action == "PEC2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC2P8")
    elif action == "PEC3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC3P8")
    elif action == "PEC4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC4P3")
    elif action == "PEC5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC5P8")
    elif action == "PEC6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC6P3")
    elif action == "PEC7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("PEC7P2")
    elif action == "V2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V2P1")
    elif action == "V3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V3P8")
    elif action == "V4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("V4P3")
    elif action == "N1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N1P1")
    elif action == "N2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N2P2")
    elif action == "N3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("N3P1")
    elif action == "R1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R1P1")
    elif action == "R2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R2P1")
    elif action == "R3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R3P1")
    elif action == "R4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R4P1")
    elif action == "R5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("R5P1")
        
    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("excelente")
    elif action == "gj6":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Sigamos_jugando")


    elif action == "nt1":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("tu_puedes")
    elif action=="nt4":
        pubEmotions.publish("sad")
        pubSpeaker.publish("de_nada")
    elif action=="nt5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("si")
    elif action=="nt6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Gracias")
    elif action=="nt7":
        pubEmotions.publish("talk")
        pubSpeaker.publish("alegra_escuchar")
        
        
    elif action == "nt8":
        pubSpeaker.publish("Me_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt9":
        pubSpeaker.publish("No_me_pegues_duele")
        time.sleep(0.5)
        pubEmotions.publish("angry")
    elif action == "nt10":
        pubSpeaker.publish("Me_estas_lastimando")
        time.sleep(0.5)
        pubEmotions.publish("sad")
    elif action=="nt11":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="nt12":
        pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="nt13":
        pubEmotions.publish("talk")
        pubSpeaker.publish("no")        
        
        
        
    
    elif action=="nt14":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt15":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt16":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")    
    elif action=="nt17":
        pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t18":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")


    elif action == "happy":
        pubEmotions.publish("happy")
    elif action == "sad":
        pubEmotions.publish("sad")
    elif action == "angry":
        pubEmotions.publish("angry")
    elif action == "surprise":
        pubEmotions.publish("surprise")
    elif action == "neutral":
        pubEmotions.publish("neutral")
    

    templateData = {
        'title' : 'P8',
    }
    return render_template(template, **templateData)
    
if __name__ == "__main__":
   app.run(host='0.0.0.0', port=5000, debug=True)

