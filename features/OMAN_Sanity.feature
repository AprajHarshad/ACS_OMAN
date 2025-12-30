Feature: Oman Sanity

  Background:
    Given I launch the OMAN browser

Scenario: Oman Export FDC flow
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    And Ad-hoc Requests label should be displayed
    # And I click the OMAN 1Y button
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Export Job Maintenance
    And I should see the Export Job List label
    And Click on Export New Job button
    # When I click on QUICK AWB link    
    # Navigate to Export Job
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

# E-Docket
# And Click on Export E-Docket Upload file button
# And Verify the message
# And Click on Export E-Docket SUBMIT button



    And Click on Edit button on Export Job List
    And I should see Export Jobs Details page
    And Click on Export ASSIGN AWB button
    And Select the required Airline for Export
    And Enter the MAWB number
    And Click on Export Assign AWB SAVE button
# And Check the Completed Job Details status

# Ad hoc Rates
# And Click on Export + Ad hoc Rate
# And Enter Export Freight Rate as 1
# And Select Export Product Code
# And Enter Export Remarks
# And Click on Export Ad hoc Rate SEND

# Book Export Flight
    And Click on Export Flights tab    
    And Click on Export MANUAL BOOKING button
    And Enter Export Airline No
    And Select Export Airline Time
# And Click on Export MANUAL BOOKING button
# And Select Export Airline from dropdown
# And Select Export Destination
# And Select Export Airline Date
# And Select Export Airline Time
# And Click on SEND BOOKING REQUEST
# And Click on YES button on Confirmation popup


# Export Airline login
# And I enter valid OMAN Airline username and password
# And I click the OMAN SignIn button
# And Search for Ad hoc Rate
# And Check for the Ad hoc Rate Requests page header
# And Click on eye icon of first entry in Ad hoc Rate table
# And Click on Export ACCEPT RATE
# And Search for Booking Request
# And Check for the Freight Booking Request page header
# And Click on eye icon of first entry in Freight Booking table
# And Click on Export CONFIRM BOOKING button

# Book GHA
# And Check the Export BOOKING CONFIRMED status
# And Click on Export Submit To GHA arrow

# Book Slot
# And Click on Export eye icon of first entry in Master Jobs table
# And Click on Export GENERATE TOKEN button
# And Check the Export Book Slot page header
# And Select the Export 1-hour time slot
# And Enter the Export Vehicle No
# And Enter the Export Driver Name
# And Enter the Export Driver Mob No
# And Enter the Export Driver License
# And Click on SAVE button

# Yard Check in
# And Enter Username and Password for Export TPS login
# And Click on Sign In for Export TPS
# And Search for Yard Check In
# And Check the Export YARD CHECK IN page header
# And Click on Arrow icon of first entry in Export YARD CHECK IN table


# GHA Login
# And Enter Username and Password for Export GHA login
# And Click on Sign In for Export GHA
# And Search for Slot Dock Summary
# And Check the Export Slot Dock Summary page header
# And Click on Eye icon of first entry in Export SLOT DOCK SUMMARY LIST table
# And Click on Export DOCK IN button
# And Click on Export Action button
# And Click on SUBMIT button on Export Manual Warehouse Acceptance popup
# And Click on Export DOCK OUT button

# And Check the Export DOCK OUT status in Master Jobs table

        
Scenario: Oman Export Quick AWB flow
    When I open the login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    # And I click the 1Y button
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Export Job Maintenance
    And I should see the Export Job List label
    Then I click the "+" button to add a new job
    # When I click on QUICK AWB link
    Then I should see the Create Quick AWB page    
    # And I select Shipment Type as DIRECT
    And I enter "157" in the Prefix field
    And I enter AWB No in the MAWB No. field
    And I enter "10" in the NoP field
    And I enter "100" in the Gr Wt field
    # And I enter Flight Code as "W7"
    And I enter "1122" in the fltNo field
    # CALENDAR DATE ===========================================================================    
    And I enter Flt date in the Flt date field  
    # CALENDAR DATE ===========================================================================
    And I enter "PERISHABLE" in the Nature of Goods field
    And I enter "PERISHABLE" in the Commodity field 
    And I select "PERISHABLE" from the SHC dropdown
    And I select "SHIVAJI" in the Destination dropdown

    # Add Dimension
    # And I click on Add Dimension
    # And I enter Pieces
    # And I enter Length
    # And I enter Width
    # And I enter Height
    # And I click on tab button 3 times
    # And I click on Cargo Information Detail SAVE button

    When I click on Create Quick AWB SAVE button 


Scenario: Oman Export ACI flow 
    When I open the OMAN login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    # And I click the 1Y button
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Export Job Maintenance
    And I should see the Export Job List label

Scenario: Oman Import ACI flow
    When I open the login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    # And I click the 1Y button
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Import Job Maintenance
    And I should see the Import Job List label  

Scenario: Oman Import Quick AWB flow
    When I open the login page
    And I enter valid OMAN Freight Forwarder username and password
    And I click the OMAN SignIn button
    And I should see the OMAN HOME page
    # And I click the 1Y button
    And I hover over the OMAN sidebar to expand it
    And I search for Job Maintenance in the sidebar
    And I click on Import Job Maintenance
    And I should see the Import Job List label
    Then I click the "+" button to add a new job
    # When I click on QUICK AWB link
    Then I should see the Create Quick AWB page    
    # And I select Shipment Type as DIRECT
    And I enter "157" in the Prefix field
    And I enter AWB No in the MAWB No. field
    And I enter "10" in the NoP field
    And I enter "100" in the Gr Wt field
    # And I enter Flight Code as "W7"
    And I enter "1122" in the fltNo field
    # CALENDAR DATE ===========================================================================    
    And I enter Flt date in the Flt date field  
    # CALENDAR DATE ==========================================================================
    And I enter "PERISHABLE" in the Nature of Goods field
    And I enter "PERISHABLE" in the Commodity field 
    And I select "PERISHABLE" from the SHC dropdown
    And I select "SHIVAJI" in the Origin dropdown
    # When I click on Create Quick AWB SAVE button 




# Scenario: Assign AWB
#     When I open the OMAN login page
#     And I enter valid OMAN Freight Forwarder username and password
#     And I click the OMAN SignIn button
#     And I should see the OMAN HOME page
#     And Ad-hoc Requests label should be displayed
#     And I hover over the OMAN sidebar to expand it
#     And I search for Job Maintenance in the sidebar
#     And I click on Export Job Maintenance
#     And I should see the Export Job List label
#     And Click on Edit button on Export Job List
#     And I should see Export Jobs Details page
#     And Click on Export Flights tab    
#     And Click on Export MANUAL BOOKING button
#     And Enter Export Airline No
#     And Select Export Airline Time
#     And Select Export Space Allocation Code



# And Click on SEND BOOKING REQUEST
# And Click on YES button on Confirmation popup

