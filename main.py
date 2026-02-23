# Copyright (C) 2025 Carlos Henrique Fucuchima
# Este programa é software livre sob os termos da GNU AGPL-3.0.
# Veja LICENSE para mais detalhes.

import time
from datetime import datetime

from PySide2.QtUiTools import QUiLoader
from PySide2 import QtCore , QtWidgets
from PySide2.QtGui import QIcon
from PySide2.QtCore import QTimer
import sys
import os
import threading
import cv2


#//////////IMPORT DOS MODELOS///////////////////////
import GLS_INF as ModelGLS_cls



#////////////////INIT DOS MODELS////////////////////
def load_inji_Ifs():
    inf = ('< Information > ' +'\n'
           +'ModelName: ' + ModelGLS_cls.ModelName + '\n'
           +'Model Port: ' + str(ModelGLS_cls.portServer) + '\n'
            'Model Mode: ' + ModelGLS_cls.ModelMode)
    window.lbinf.setText(inf)
    ModelGLS_cls.initModel()
    ModelGLS_cls.InitServer()
    return True




#///////////////FUNCAO DE TESTE DAS IMAGENS?/////////
def ModelTestImg(TModel):
    path = None
    if path is None:
        path = QtWidgets.QFileDialog.getOpenFileName(None, 'Load an Image', 'd:/', 'image Files (*.jpg *.png'')')[0]
    if path != '':  # If they cancel the dialog, path will be an empty string
        print(path)
        img = cv2.imread(path)
        #img2 = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = TModel.TestModel(img)
        #results.render()
        results[0].show()
    else:
        ...

#///////////////FUNCAO DE TESTE DAS IMAGENS?/////////

def myTimer():
    now = datetime.now() # current date and time
    date_time = now.strftime("%Y年%m月%d日 %H:%M:%S")
    window.statusBar().showMessage(date_time)


#//////////////////////////Load do Form//////////////////////////
loader = QUiLoader()
app = QtWidgets.QApplication(sys.argv)
window = loader.load("GUI/main.ui", None)
window.setWindowFlags(QtCore.Qt.WindowMinimizeButtonHint)
window.setWindowTitle("GAISHU TAPE CLASSIFICATION SERVER")
appIcon = QIcon("GUI/ic.png")
window.setWindowIcon(appIcon)
#/////////////////////////Acoes dos Controles////////////////////
closeIcon = QIcon("GUI/close.png")
window.action_CloseApp.setIcon(closeIcon)
window.action_CloseApp.triggered.connect(lambda :sys.exit(0))
#_____________________________________________________________________
window.action_CloseApp.setIcon(closeIcon)

window.btnTest_inji.clicked.connect(lambda :ModelTestImg(ModelGLS_cls))

#_____________________________________________________________________
apppath =os.getcwd()#Get Application Folder Adress...To Open Folders...
window.btnOpenFolder_inji.clicked.connect(lambda :os.startfile(apppath + '/Models/GaishuModel'))

#Timer de disparo na thrade do form
timer = QTimer()
timer.timeout.connect(myTimer)
timer.start(100)

#////////////////////////Inicia os Sockets de comunicacao////////
inji = threading.Thread(target=load_inji_Ifs, daemon=True)
inji.start()


#////////////////////////Executa o Inicio do Form////////////////
# window.show()
window.showMinimized()
app.exec_()


