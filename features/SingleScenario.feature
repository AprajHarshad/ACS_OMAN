Feature: Oman Sanity features

  Background:
    Given I launch the OMAN browser

Scenario: Check OMAN application with Freight Forwarder credentials     
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
Scenario: Check for Export Job Maintenance within OMAN application    
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Export Job Maintenance
    And I should see the Export Job List label
    # And Click on Edit button on Export Job List

Scenario: Check for Export FULL DATA CAPTURE within OMAN application
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Export Job Maintenance
    And I should see the Export Job List label
    And Click on Export New Job button
    And Click on Export JOB DETAILS - FULL DATA CAPTURE
    And Check for the Create Export Job page header

Scenario: Check for Export Shipment details within OMAN application
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Export Job Maintenance
    And I should see the Export Job List label
    And Click on Export New Job button
    And Click on Export JOB DETAILS - FULL DATA CAPTURE
    And Check for the Create Export Job page header    
    # Shipment
    And Select required Export Shipper
    And Select required Export Consignee
    And Enter Export Reference Number
    And Select Export Shipment Date
    And Select Export Shipment Time
    And Select Export Destination Airports

Scenario: Check for Export Cargo details within OMAN application
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Export Job Maintenance
    And I should see the Export Job List label
    And Click on Export New Job button
    And Click on Export JOB DETAILS - FULL DATA CAPTURE
    And Check for the Create Export Job page header    
    # Shipment
    And Select required Export Shipper
    And Select required Export Consignee
    And Enter Export Reference Number
    And Select Export Shipment Date
    And Select Export Shipment Time
    And Select Export Destination Airports
    # Cargo
    And Enter Export Total pieces
    And Enter Export Gross Weight
    And Enter Export Total Volume
    And Enter Export Nature of Goods
    And Enter Export Commodity
    And Enter Export SHC
    And Click on Export SAVE JOB
    And I should see the Export Job List label
    # And I select From Date as Today's date    

Scenario: Check for Export Assign AWB within OMAN application
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Export Job Maintenance
    And I should see the Export Job List label
    And Click on Edit button on Export Job List
    And I should see Export Jobs Details page
    And Click on Export ASSIGN AWB button
    And Select the required Airline for Export
    And Enter the MAWB number
    And Click on Export Assign AWB SAVE button
   
Scenario: Check for Stock Management with Freight Forwarder
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Stocks in the sidebar
    And I click on Stocks and navigate to Stock Management
    And I should see Available Stock page
    And I click on Create Document button on Available Stock page
    And I should see the Create Stock page

Scenario: Check for Stock Management with Airline
    When I open the OMAN login page
    And I enter valid OMAN Airline username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Stocks in the sidebar
    And I click on Stocks and navigate to Stock Management
    And I should see Available Stock page
    And I click on Create Document button on Available Stock page
    And I should see the Create Stock page

Scenario: Check for Oman Export Quick AWB flow
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Export Job Maintenance
    And I should see the Export Job List label
    Then I click the "+" button to add a new job
    Then I should see the Create Quick AWB page
    And I enter "157" in the Prefix field
    And I enter AWB No in the MAWB No. field
    And I enter "10" in the NoP field
    And I enter "100" in the Gr Wt field
    And I enter "1122" in the fltNo field
    # CALENDAR DATE ===========================================================================    
    And I enter Flt date in the Flt date field  
    # CALENDAR DATE ===========================================================================
    And I enter "PERISHABLE" in the Nature of Goods field
    And I enter "PERISHABLE" in the Commodity field 
    And I select "PERISHABLE" from the SHC dropdown
    And I select "SHIVAJI" in the Destination dropdown
    # Add Dimension
    When I click on Add Dimension
    When I enter Pieces
    When I enter Length
    When I enter Width
    When I enter Height
    When I click on Cargo Information Detail SAVE button
    When I click on Create Quick AWB SAVE button 

Scenario: Check for Oman Export ACI flow
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page    
Scenario: Check for Oman Import ACI flow
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
       
Scenario: Check for Oman Import Quick AWB flow
    When I open the OMAN login page  
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Import Job Maintenance
    And I should see the Import Job List label
    Then I click the "+" button to add a new job
    Then I should see the Create Quick AWB page 
    And I enter "157" in the Prefix field
    And I enter AWB No in the MAWB No. field
    And I enter "10" in the NoP field
    And I enter "100" in the Gr Wt field  
    And I enter "1122" in the fltNo field
    # CALENDAR DATE ===========================================================================    
    And I enter Flt date in the Flt date field  
    # CALENDAR DATE ==========================================================================
    And I enter "PERISHABLE" in the Nature of Goods field
    And I enter "PERISHABLE" in the Commodity field 
    And I select "PERISHABLE" from the SHC dropdown
    And I select "SHIVAJI" in the Origin dropdown

Scenario: Check for Oman Airline operations
    When I open the OMAN login page
    And I enter valid OMAN Airline username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Booking Request in the sidebar

Scenario: Check for Oman GHA operations
    When I open the OMAN login page
    And I enter valid OMAN GHA username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page       
    And I hover over the OMAN sidebar to expand it
    And I search for Slot Dock Summary in the sidebar    
Scenario: Check for Oman TPS operations
    When I open the OMAN login page
    And I enter valid OMAN TPS username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And I hover over the OMAN sidebar to expand it
    And I search for Yard Check In in the sidebar 