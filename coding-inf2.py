

import csv
from graphics import *
import matplotlib.pyplot as plt

def getFilePath():
    dialog = GraphWin("Enter File Path", 500, 200)
    dialog.setBackground(color_rgb(245, 245, 245))

    title = Text(Point(250, 30), "Enter CSV File Path:")
    title.setSize(12)
    title.setStyle("bold")
    title.draw(dialog)

    instructions = Text(Point(250, 55), "Enter the full path to your CSV file")
    instructions.setSize(9)
    instructions.setTextColor("gray")
    instructions.draw(dialog)

    inputBox = Entry(Point(250, 90), 50)
    inputBox.setFill("white")
    inputBox.draw(dialog)

    okBtn = Rectangle(Point(150, 130), Point(230, 165))
    okBtn.setFill(color_rgb(34, 87, 50))
    okBtn.setOutline(color_rgb(25, 65, 38))
    okBtn.setWidth(2)
    okBtn.draw(dialog)

    okText = Text(Point(190, 147.5), "OK")
    okText.setSize(11)
    okText.setStyle("bold")
    okText.setTextColor("white")
    okText.draw(dialog)

    cancelBtn = Rectangle(Point(270, 130), Point(350, 165))
    cancelBtn.setFill("lightgray")
    cancelBtn.setOutline("gray")
    cancelBtn.setWidth(2)
    cancelBtn.draw(dialog)

    cancelText = Text(Point(310, 147.5), "Cancel")
    cancelText.setSize(11)
    cancelText.setStyle("bold")
    cancelText.setTextColor(color_rgb(50, 50, 50))
    cancelText.draw(dialog)

    filePath = None

    while True:
        click = dialog.getMouse()
        x = click.getX()
        y = click.getY()

        if 150 <= x <= 230 and 130 <= y <= 165:
            filePath = inputBox.getText()
            break

        if 270 <= x <= 350 and 130 <= y <= 165:
            filePath = None
            break

    dialog.close()
    return filePath


def validateHeaders(headers):
    required = ['Date', 'Platform', 'Followers', 'Posts',
                'Likes', 'Comments', 'Shares', 'Reach', 'AdSpendEUR']

    for col in required:
        if col not in headers:
            return False
    return True


def readData(filePath):
    try:
        infile = open(filePath, 'r')
        reader = csv.DictReader(infile)
        headers = reader.fieldnames

        if not validateHeaders(headers):
            infile.close()
            return None, "Invalid CSV structure: Missing required columns"

        data = []
        for row in reader:
            try:
                record = {
                    'Date': row['Date'],
                    'Platform': row['Platform'],
                    'Followers': int(row['Followers']),
                    'Posts': int(row['Posts']),
                    'Likes': int(row['Likes']),
                    'Comments': int(row['Comments']),
                    'Shares': int(row['Shares']),
                    'Reach': int(row['Reach']),
                    'AdSpendEUR': float(row['AdSpendEUR'])
                }
                data.append(record)
            except ValueError:
                infile.close()
                return None, "Data validation error"

        infile.close()

        if len(data) == 0:
            return None, "CSV file is empty"

        return data, None

    except FileNotFoundError:
        return None, "File not found"


def engagementRate(likes, comments, shares, reach):
    if reach == 0:
        return 0.0
    total = likes + comments + shares
    return (total / reach) * 100


def followerGrowth(current, previous):
    if previous == 0:
        return 0.0
    return ((current - previous) / previous) * 100


def adEfficiency(reach, adSpend):
    if adSpend == 0:
        return 0.0
    return reach / adSpend


def computeMetrics(data):
    sortedData = sorted(data, key=lambda x: (x['Platform'], x['Date']))

    prevFollowers = {}

    for record in sortedData:
        platform = record['Platform']

        record['EngagementRate'] = engagementRate(
            record['Likes'],
            record['Comments'],
            record['Shares'],
            record['Reach']
        )

        if platform in prevFollowers:
            record['FollowerGrowth'] = followerGrowth(
                record['Followers'],
                prevFollowers[platform]
            )
        else:
            record['FollowerGrowth'] = 0.0

        record['AdEfficiency'] = adEfficiency(
            record['Reach'],
            record['AdSpendEUR']
        )

        prevFollowers[platform] = record['Followers']

    return sortedData


def getVariables(data):

    if not data or len(data) == 0:
        return []

    return ['Date', 'Platform', 'Followers', 'Posts', 'Likes',
            'Comments', 'Shares', 'Reach', 'AdSpendEUR',
            'EngagementRate', 'FollowerGrowth', 'AdEfficiency']


def createWindow(): # main window
    win = GraphWin("InfluenceScope - Social Media Analytics", 900, 700)
    win.setBackground(color_rgb(34, 87, 50))

    drawField(win)

    return win


def drawField(win): # the background
    border = Rectangle(Point(50, 130), Point(850, 630))
    border.setOutline("white")
    border.setWidth(3)
    border.draw(win)

    centerLine = Line(Point(450, 130), Point(450, 630))
    centerLine.setFill("white")
    centerLine.setWidth(2)
    centerLine.draw(win)

    centerCircle = Circle(Point(450, 380), 60)
    centerCircle.setOutline("white")
    centerCircle.setWidth(2)
    centerCircle.draw(win)

    centerSpot = Circle(Point(450, 380), 3)
    centerSpot.setFill("white")
    centerSpot.setOutline("white")
    centerSpot.draw(win)

    leftPenalty = Rectangle(Point(50, 255), Point(180, 505))
    leftPenalty.setOutline("white")
    leftPenalty.setWidth(2)
    leftPenalty.draw(win)

    rightPenalty = Rectangle(Point(720, 255), Point(850, 505))
    rightPenalty.setOutline("white")
    rightPenalty.setWidth(2)
    rightPenalty.draw(win)

    leftGoal = Rectangle(Point(50, 320), Point(120, 440))
    leftGoal.setOutline("white")
    leftGoal.setWidth(2)
    leftGoal.draw(win)

    rightGoal = Rectangle(Point(780, 320), Point(850, 440))
    rightGoal.setOutline("white")
    rightGoal.setWidth(2)
    rightGoal.draw(win)

    corners = [Point(50, 130), Point(850, 130), Point(50, 630), Point(850, 630)]
    for corner in corners:
        arc = Circle(corner, 15)
        arc.setOutline("white")
        arc.setWidth(2)
        arc.draw(win)


def drawTitle(win):
    titleBg = Rectangle(Point(0, 0), Point(900, 90))
    titleBg.setFill(color_rgb(0, 0, 0))
    titleBg.setOutline("")
    titleBg.draw(win)

    title = Text(Point(450, 35), "InfluenceScope")
    title.setSize(28)
    title.setStyle("bold")
    title.setTextColor("white")
    title.draw(win)

    subtitle = Text(Point(450, 65), "Social Media Analytics Dashboard")
    subtitle.setSize(12)
    subtitle.setTextColor(color_rgb(200, 200, 200))
    subtitle.draw(win)


def createButton(win, center, width, height, label):
    x = center.getX()
    y = center.getY()

    button = Rectangle(
        Point(x - width / 2, y - height / 2),
        Point(x + width / 2, y + height / 2)
    )
    button.setFill("white")
    button.setOutline(color_rgb(100, 100, 100))
    button.setWidth(1)
    button.draw(win)

    text = Text(center, label)
    text.setSize(11)
    text.setStyle("bold")
    text.setTextColor(color_rgb(50, 50, 50))
    text.draw(win)

    return button, text


def createStyledButton(win, center, width, height, label):
    x = center.getX()
    y = center.getY()

    button = Rectangle(
        Point(x - width / 2, y - height / 2),
        Point(x + width / 2, y + height / 2)
    )
    button.setFill(color_rgb(34, 87, 50))
    button.setOutline(color_rgb(25, 65, 38))
    button.setWidth(2)
    button.draw(win)

    text = Text(center, label)
    text.setSize(12)
    text.setStyle("bold")
    text.setTextColor("white")
    text.draw(win)

    return button, text


def clicked(button, clickPoint):
    p1 = button.getP1()
    p2 = button.getP2()
    x = clickPoint.getX()
    y = clickPoint.getY()

    return p1.getX() <= x <= p2.getX() and p1.getY() <= y <= p2.getY()


def showMessage(win, message, yPos, color):

    msg = Text(Point(450, yPos), message)
    msg.setSize(10)
    msg.setTextColor(color)
    msg.draw(win)
    return msg


def clearMessages(messages):
    for msg in messages:
        if msg:
            msg.undraw()


def selectVariables(variables):

    selWin = GraphWin("Select Variables (Max 3)", 450, 550)
    selWin.setBackground(color_rgb(245, 245, 245))

    titleBg = Rectangle(Point(0, 0), Point(450, 60))
    titleBg.setFill(color_rgb(34, 87, 50))
    titleBg.setOutline("")
    titleBg.draw(selWin)

    title = Text(Point(225, 30), "Select up to 3 variables:")
    title.setSize(14)
    title.setStyle("bold")
    title.setTextColor("white")
    title.draw(selWin)

    checkboxes = []
    states = []
    yStart = 90

    for i in range(len(variables)):
        y = yStart + (i * 35)

        box = Rectangle(Point(30, y - 10), Point(50, y + 10))
        box.setFill("white")
        box.setOutline(color_rgb(34, 87, 50))
        box.setWidth(2)
        box.draw(selWin)

        label = Text(Point(240, y), variables[i])
        label.setSize(11)
        label.setTextColor(color_rgb(50, 50, 50))
        label.draw(selWin)

        checkboxes.append(box)
        states.append(False)

    confirmBtn, confirmTxt = createStyledButton(
        selWin, Point(225, 510), 140, 35, "Confirm"
    )

    msg = Text(Point(225, 470), "")
    msg.setSize(10)
    msg.setTextColor("red")
    msg.draw(selWin)

    selected = []

    while True:
        click = selWin.getMouse()

        if clicked(confirmBtn, click):
            selected = []
            for i in range(len(states)):
                if states[i]:
                    selected.append(variables[i])

            if len(selected) == 0:
                msg.setText("Please select at least one variable")
            else:
                break

        for i in range(len(checkboxes)):
            if clicked(checkboxes[i], click):
                count = 0
                for state in states:
                    if state:
                        count = count + 1

                if states[i]:
                    states[i] = False
                    checkboxes[i].setFill("white")
                    msg.setText("")
                elif count < 3:
                    states[i] = True
                    checkboxes[i].setFill(color_rgb(34, 87, 50))
                    msg.setText("")
                else:
                    msg.setText("Maximum 3 variables allowed")

    selWin.close()
    return selected


def selectVisualization():

    vizWin = GraphWin("Choose Visualization Type", 450, 350)
    vizWin.setBackground(color_rgb(245, 245, 245))

    titleBg = Rectangle(Point(0, 0), Point(450, 60))
    titleBg.setFill(color_rgb(34, 87, 50))
    titleBg.setOutline("")
    titleBg.draw(vizWin)

    title = Text(Point(225, 30), "Select Visualization Type:")
    title.setSize(14)
    title.setStyle("bold")
    title.setTextColor("white")
    title.draw(vizWin)

    barBtn, barTxt = createStyledButton(vizWin, Point(225, 120), 220, 45, "Bar Chart")
    lineBtn, lineTxt = createStyledButton(vizWin, Point(225, 190), 220, 45, "Line Chart")
    scatterBtn, scatterTxt = createStyledButton(vizWin, Point(225, 260), 220, 45, "Scatter Plot")

    vizType = None

    while True:
        click = vizWin.getMouse()

        if clicked(barBtn, click):
            vizType = 'bar'
            break
        elif clicked(lineBtn, click):
            vizType = 'line'
            break
        elif clicked(scatterBtn, click):
            vizType = 'scatter'
            break

    vizWin.close()
    return vizType


def preparePlotData(data, variables):
    plotData = {}

    for var in variables:
        plotData[var] = []

    for record in data:
        for var in variables:
            if var in record:
                plotData[var].append(record[var])

    return plotData


def createPlot(data, variables, vizType):

    plotData = preparePlotData(data, variables)

    plt.figure(figsize=(12, 6))

    if vizType == 'bar':
        makeBarChart(plotData, variables)
    elif vizType == 'line':
        makeLineChart(plotData, variables)
    elif vizType == 'scatter':
        makeScatterPlot(plotData, variables)

    plt.show(block=False)



def makeBarChart(plotData, variables):

    x = range(len(plotData[variables[0]]))
    width = 0.8 / len(variables)

    for i in range(len(variables)):
        offset = width * i
        xPos = []
        for pos in x:
            xPos.append(pos + offset)
        plt.bar(xPos, plotData[variables[i]], width=width, label=variables[i], alpha=0.8)

    plt.xlabel('Records')
    plt.ylabel('Values')
    plt.title('Social Media Metrics - Bar Chart')
    plt.legend()
    plt.grid()


def makeLineChart(plotData, variables):

    x = range(len(plotData[variables[0]]))

    for var in variables:
        plt.plot(x, plotData[var], marker='o', label=var, linewidth=2)

    plt.xlabel('Records')
    plt.ylabel('Values')
    plt.title('Social Media Metrics - Line Chart')
    plt.legend()
    plt.grid()


def makeScatterPlot(plotData, variables):

    if len(variables) == 1:
        x = range(len(plotData[variables[0]]))
        plt.scatter(x, plotData[variables[0]], alpha=0.6, s=100)
        plt.xlabel('Record Index')
        plt.ylabel(variables[0])
    elif len(variables) == 2:
        plt.scatter(plotData[variables[0]], plotData[variables[1]], alpha=0.6, s=100)
        plt.xlabel(variables[0])
        plt.ylabel(variables[1])
    else:
        scatter = plt.scatter(
            plotData[variables[0]],
            plotData[variables[1]],
            c=plotData[variables[2]],
            alpha=0.6,
            s=100,
            cmap='viridis'
        )
        plt.xlabel(variables[0])
        plt.ylabel(variables[1])
        plt.colorbar(scatter, label=variables[2])

    plt.title('Social Media Metrics - Scatter Plot')
    plt.grid()

#####
#main
#####
def main():
    win = createWindow()
    drawTitle(win)

    yStart = 240
    spacing = 60

    loadBtn, loadTxt = createButton(win, Point(450, yStart), 220, 40, "Load CSV File")
    varBtn, varTxt = createButton(win, Point(450, yStart + spacing), 220, 40, "Pick Variables")
    vizBtn, vizTxt = createButton(win, Point(450, yStart + spacing * 2), 220, 40, "Choose Visualization")
    plotBtn, plotTxt = createButton(win, Point(450, yStart + spacing * 3), 220, 40, "Plot")
    swapBtn, swapTxt = createButton(win, Point(450, yStart + spacing * 4), 220, 40, "Swap File")
    exitBtn, exitTxt = createButton(win, Point(450, yStart + spacing * 5), 220, 40, "Exit")

    data = None
    selectedVars = None
    selectedViz = None
    messages = []

    while True:
        click = win.getMouse()

        clearMessages(messages)
        messages = []

        if clicked(loadBtn, click):
            filePath = getFilePath()

            if filePath:
                rawData, error = readData(filePath)

                if error:
                    msg = showMessage(win, "Error: " + error, 650, "red")
                    messages.append(msg)
                else:
                    data = computeMetrics(rawData)
                    msg = showMessage(win, "File loaded successfully! (" + str(len(data)) + " records)", 650, "white")
                    messages.append(msg)
                    selectedVars = None
                    selectedViz = None
            else:
                msg = showMessage(win, "No file selected", 650, "yellow")
                messages.append(msg)

        elif clicked(varBtn, click):
            if data == None:
                msg = showMessage(win, "Please load a CSV file first", 650, "red")
                messages.append(msg)
            else:
                variables = getVariables(data)
                selectedVars = selectVariables(variables)
                varList = ", ".join(selectedVars)
                msg = showMessage(win, "Selected: " + varList, 650, "white")
                messages.append(msg)

        elif clicked(vizBtn, click):
            if data == None:
                msg = showMessage(win, "Please load a CSV file first", 650, "red")
                messages.append(msg)
            else:
                selectedViz = selectVisualization()
                vizNames = {'bar': 'Bar Chart', 'line': 'Line Chart', 'scatter': 'Scatter Plot'}
                msg = showMessage(win, "Visualization: " + vizNames[selectedViz], 650, "white")
                messages.append(msg)

        elif clicked(plotBtn, click):
            if data == None:
                msg = showMessage(win, "Please load a CSV file first", 650, "red")
                messages.append(msg)
            elif selectedVars == None:
                msg = showMessage(win, "Please select variables first", 650, "red")
                messages.append(msg)
            elif selectedViz == None:
                msg = showMessage(win, "Please choose a visualization type", 650, "red")
                messages.append(msg)
            else:
                createPlot(data, selectedVars, selectedViz)
                msg = showMessage(win, "Plot generated successfully", 650, "white")
                messages.append(msg)

        elif clicked(swapBtn, click):
            data = None
            selectedVars = None
            selectedViz = None
            msg = showMessage(win, "Ready to load new file", 650, "white")
            messages.append(msg)
        elif clicked(exitBtn, click):
            break

    win.close()


if __name__ == "__main__":
    main()