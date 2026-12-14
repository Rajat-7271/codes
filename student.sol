// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract StudentData {

    // Structure
    struct Student {
        uint rollNo;
        string name;
        uint age;
    }

    // Array of students
    Student[] public students;

    // Add student
    function addStudent(
        uint _rollNo,
        string memory _name,
        uint _age
    ) public {
        students.push(Student(_rollNo, _name, _age));
    }

    // Get student details
    function getStudent(uint index)
        public
        view
        returns (uint, string memory, uint)
    {
        Student memory s = students[index];
        return (s.rollNo, s.name, s.age);
    }

    // Get total number of students
    function getStudentCount() public view returns (uint) {
        return students.length;
    }

    // Fallback function
    fallback() external payable {
    }
}
