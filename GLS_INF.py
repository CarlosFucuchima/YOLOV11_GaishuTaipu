# -*- coding: utf-8 -*-
# Copyright (C) 2025 Carlos Henrique Fucuchima
# Este programa é software livre sob os termos da GNU AGPL-3.0.
# Veja LICENSE para mais detalhes.


import time
import numpy as np
import os

import threading, os
import socket
import numpy as np
import cv2
import torch
from ultralytics import YOLO
import configparser

config = configparser.ConfigParser()
config.read('Models/GaishuModel/Gaishu_Model.ini')

portServer = int(config['Settings']['ServerPort'])
portSendTCP = int(config['Settings']['SendPort'])
MinThreh = float(config['Settings']['MinThrehVal'])
ModelPath = config['Settings']['ModelPath']
ModelName = config['Settings']['ModelName']
LastUpdate = config['Settings']['Update']
AppVersion = config['Settings']['Version']
AppName = config['Settings']['AppName']
ModelMode = config['Settings']['Mode']
BGR2RGB = config['Settings']['ColorMode']
SHOWIMG = config['Settings']['ShowImage']


paths = {
    'MODEL': os.path.join(ModelPath,ModelName),
    'LABELS': os.path.join(ModelPath,'LabelMap.txt')
}

model = object
#/////////////////////////////LOAD MODEL//////////////////////////////////////////////////////////
def initModel():
    global model
    start_time = time.time()
    # model = torch.hub.load('yolov5', 'custom', path=paths['MODEL'], source='local',device=ModelMode )
    model = YOLO(paths['MODEL'])  # load a custom model
    end_time = time.time()
    elapsed_time = end_time - start_time
    print('Model Labels : ')
    print(model.names)
    print('Model Load in = Elapsed time: ' + str(elapsed_time) + 's')
    print('****************************************************************************************')
   # print (paths['MODEL'])
#/////////////////////////////LOAD MODEL//////////////////////////////////////////////////////////

LabelsIndex = [line.strip() for line in open(paths['LABELS'], 'r', encoding='utf-8')]

#/////////////////////////////LOAD LABELS FROM SETTING////////////////////////////////////////////


#/////////////////////////////LOAD LABELS FROM SETTING////////////////////////////////////////////
def TestModel(IMG):
    results = model(IMG)
    return results


def Inferencia(imagem):

    results = model(imagem)
    # print(results)
    # print(results.xyxy[0])
    ResultsOfModel = 'Measured new image in: ' + 'str(measureSpeed)' + 'ms'

    boxes = []  # Para armazenar apenas os boxes apos a varredura de porcentagem no loop
    nomes = []  # Para armazenar apenas os nome(ids) apos a varredura de porcentagem no loop
    scores = []  # Para armazenar apenas as Porcentagens apos a varredura de porcentagem no loop

    # for r in results.xyxy[0]:
    #     x1 = int(r[0].item())
    #     y1 = int(r[1].item())
    #     x2 = int(r[2].item())
    #     y2 = int(r[3].item())
    #     score = r[4].item()
    #     label = r[5].item()
    #     # start_point = (x1, y1)
    #     # end_point = (x2, y2)
    #     # color = (0, 255, 0)
    #     # thickness = 1
    #     if score > MinThreh:
    #         bbx = [x1,y1,x2,y2]
    #         boxes.append(bbx)
    #         scores.append(score*100)
    #         nomes.append(LabelsIndex[int(label)])
    #         # img = cv2.rectangle(img, start_point, end_point, color, thickness)
    probs = results[0].probs  # Pega os Resultados da Inferencia
    Top1 = probs.top1  # Pega o Top 1
    Top1Conf = probs.top1conf  # Pega a Porcentagem de Certesa
    Names = model.names  # Pega os Nomes definidos no Modelo ao treinar
    Top1name = Names[Top1]  # Pego o Nome no Top1

    boxes.append([10,100,10,150])
    scores.append(Top1Conf.item())
    nomes.append(Top1name)

    if SHOWIMG == '1':
        results[0].show()
        print('Debug Image Showing')
    return [boxes, nomes, scores]


class SocketApp:
    def __init__(self):
        print('Start TCP Tranfers OK...')
        pass


# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
def SendToVb(msg):
    TCP_IP = '127.0.0.1'
    TCP_PORT = portSendTCP
    #    BUFFER_SIZE = 8192
    MESSAGE = str.encode(msg)
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((TCP_IP, TCP_PORT))
    s.send(MESSAGE)
    #     resp_vb = s.recv(BUFFER_SIZE)
    s.close()


#     print ("received Resp:|", resp_vb)
# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>


def sockFunc(images):
    ...
    elapsed = []  # Lista que armazena Tempos de leitura Nao necessario app final
    start_time = time.time()  # Usado para medir o tempo de leitura apenas

    nparr = np.frombuffer(images, np.uint8)
    cvimg = cv2.imdecode(nparr, cv2.IMREAD_UNCHANGED)
    if BGR2RGB == 'BGR2RGB':
        cvimg = cv2.cvtColor(cvimg, cv2.COLOR_BGR2RGB)
        print("Image Color changed to BGR to RGB!")
    #cvimg = cv2.cvtColor(cvimg, cv2.COLOR_BGR2RGB)
    #
    end_time = time.time()  # final da medida de tempo apenas
    elapsed.append(end_time - start_time)  # pega o tempo da execucao
    mean_elapsed = sum(elapsed) / float(len(elapsed))
    TransferSpeed = mean_elapsed * 1000

    Ret = Inferencia(cvimg)
    # print(Ret)

    boxes = ''
    nomes = ''
    scores = ''
    for a in range(len(Ret[0])):
        #        h, w, c = cvimg.shape
        x1 = int(Ret[0][a][0])
        y1 = int(Ret[0][a][1])
        x2 = int(Ret[0][a][2])
        y2 = int(Ret[0][a][3])
        boxes = boxes + 'b{0},{1},{2},{3}'.format(x1, y1, x2, y2)
        nomes = nomes + '*{}'.format(Ret[1][a])
        scores = scores + 's{}'.format(Ret[2][a])

    end_time = time.time()  # final da medida de tempo apenas
    elapsed.append(end_time - start_time)  # pega o tempo da execucao
    mean_elapsed = sum(elapsed) / float(len(elapsed))
    measureSpeed = mean_elapsed * 1000
    RetornoVB = boxes + '|' + nomes + '|' + scores + '|' + str(TransferSpeed) + '|' + str(measureSpeed)
    # print(RetornoVB)

    SendToVb(RetornoVB)


def run(conn):
    while True:

        #         data = conn.recv(8192) # receber informacao
        image_chunk = conn.recv(8192)
        images = bytearray()
        while image_chunk:
            images = images + image_chunk
            image_chunk = conn.recv(8192)

        sockFunc(images)
        if not image_chunk:  # se o cliente tiver desligado
            conns.remove(conn)
            #             print('Cliente Desconectou!')
            break




conns = set()  # armazenar conxoes aqui
host, port = ('127.0.0.1', portServer)
def InitServer():
    with socket.socket() as sock:  # ligacao TCP

        sock.bind((host, port))
        sock.listen(5)  # servidor ativo
        print('               Not Close this Manualy!')
        print('')
        print('****************Artificial Intelligence**********************')
        print('Model Name: ' + ModelName + '   .')
        print('')
        print('Server started at {}:{}'.format(host, port))
        print('This Server Send Inferences Results to  Port=[ ' + str(portSendTCP) + ' ]')
        print('')
        print('Applications Work Inferences is OK...')
        print('')
        print('*********************************************')
        while True:
            conn, addr = sock.accept()  # esperar que alguem se conect
            conns.add(conn)  # adicionar conexao ao nosso set de coneccoes
            threading.Thread(target=run, args=(
                conn,)).start()  # esta coneccao vai ser independente das outra a partir de agora, vamos correr a thread na funcao run

