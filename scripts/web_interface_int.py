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
    if action == "C1_1":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubSpeaker.publish("C1_1")
        
    elif action == "C2_1":
        pubMovements.publish("wave")
        time.sleep(0.5)
        pubSpeaker.publish("C2_1")

    elif action == "C1_2":
        pubSpeaker.publish("C1_2")
    
    elif action == "C2_2":
        pubSpeaker.publish("C2_2")
    
    elif action == "C1_3":
        pubSpeaker.publish("C1_3")

    elif action == "C2_3":
        pubSpeaker.publish("C2_3")


    elif action == "C1_4":
        pubSpeaker.publish("C1_4")
        
    elif action == "C2_4":
        pubSpeaker.publish("C2_4")
        

    elif action == "C1_5":
        pubSpeaker.publish("C1_5")
        
    elif action == "C2_5":
        pubSpeaker.publish("C2_5")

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
    
if __name__ == "__main__":
   app.run(host='0.0.0.0', port=5000, debug=True)

